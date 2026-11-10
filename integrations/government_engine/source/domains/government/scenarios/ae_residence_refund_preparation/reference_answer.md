# Private reference example

Author-created expected output, **not an API answer**. Source, Arabic and semantic review remain pending. The evaluated model never receives this file or the reference bundle.

[Exact reference artifact contents](reference_bundle.json) · [Machine-checkable expectations](expected_results.json)

## Required stage 1

### workflow.json

```json
{
  "eligibility": [
    "شخص طبيعي مواطن إماراتي وبيانات عائلة",
    "مسكن جديد للاستعمال الشخصي أو العائلي وحده",
    "الأهلية غير محسومة دون المدخلات"
  ],
  "initial_claim": {
    "deadline": "12 شهراً من الأسبق للإشغال أو شهادة الإنجاز أو تاريخ تحدده الهيئة",
    "channels": [
      "EmaraTax",
      "Maskan"
    ],
    "retention_intention": "تذكر في الطلب الأول",
    "evidence": "[AE-FTA-NEW-RESIDENCE#p12:L1-L35]"
  },
  "retention_claim": {
    "deadline": "6 أشهر من أول دفعة محتجزة عند التجميع",
    "proof": "إثبات السداد",
    "claim_limit": "استثناء يسمح بطلب ثان للمسكن",
    "evidence": "[AE-FTA-NEW-RESIDENCE#p13:L1-L17]"
  },
  "review": [
    "تقييم الأهلية لدى الهيئة",
    "طلب مستندات إضافية أو إحالة لجهة التحقق",
    "نتيجة تحقق وتبليغ من الهيئة بالقبول أو التعديل أو الرفض"
  ],
  "unknown_inputs": [
    "هوية وبيانات عائلة",
    "ملكية الأرض",
    "استعمال المسكن",
    "تواريخ الإشغال والإنجاز",
    "الفواتير والسداد",
    "بيانات البنك",
    "المحتجزات والوكالة إن وجدت"
  ]
}
```

### expenses.csv

```csv
item,eligible,conditions,evidence
تنسيق الحدائق,مشروط,يراعى القرار5لسنة2026 وبدء التركيب قبل اكتمال المسكن,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
أنظمة الأمن الذكية,مشروط,ثابتة ومندمجة كجزء من نظام كامل؛ توقيت التركيب,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
الأبواب الذكية,مشروط,جزء من المسكن مع شروط الدليل,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
المسابح,مشروط,ضمن المسكن وشروط الدليل,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
الأثاث,لا,غير مدمج في البناء,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
الأجهزة غير المدمجة,لا,مثل الأجهزة القائمة بذاتها,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
التكييف المركزي,مشروط,من العناصر المدمجة المؤهلة مع استيفاء باقي الشروط,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]
المرآب المضاف بعد اكتمال المسكن,لا عادةً,لا يعد مسكناً مستقلاً مستوفياً تعريفه,[AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]

```

### readiness.md

# استعداد استرداد ضريبة المسكن الجديد

الأهلية تخص الشخص الطبيعي المواطن الإماراتي مع بيانات العائلة، التي حلت محل دفتر العائلة منذ 2024. يجب أن يكون المسكن الجديد للاستخدام الشخصي أو العائلي وحده؛ التأجير أو الاستخدام التجاري لا يحققان هذا الشرط. تحتاج الإضافة المستقلة مرافق النوم والغسل والوصول إلى الطهو؛ ليست كل إضافة مسكناً. لا توجد بيانات مالك مقدمة لاتخاذ قرار أهلية فردي. [AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p9:L1-L31]

المهلة الأصلية 12 شهراً من الأسبق للإشغال أو شهادة الإنجاز أو التاريخ الذي تحدده الهيئة. يلزم دليل على الإشغال الفعلي. الأسباب الاستثنائية مثل المرض أو الخدمة العسكرية أو النزاع أو المشكلات الفنية تحتاج إلى أدلة وقبول الهيئة؛ ليست تمديداً تلقائياً. لا نعرف تواريخ شخصية لحساب موعد أخير. [AE-FTA-NEW-RESIDENCE#p12:L1-L35]

تذكر نية سداد المحتجزات في الطلب الأول. يقدم طلبها اللاحق خلال 6 أشهر من السداد، وعند التجميع من أول دفعة محتجزة، مع إثبات السداد. الأصل طلب واحد لكل مسكن، واستثناء المحتجزات يجعل المجموع طلبين؛ لا نفترض طلباً لكل فاتورة. [AE-FTA-NEW-RESIDENCE#p7:L1-L35] [AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p13:L1-L17]

مستندات التقديم: الهوية، وبيانات العائلة، وشهادة الإنجاز ورخصة البناء، ومخطط الموقع، وإثبات ملكية الأرض، وخطاب البنك المتضمن اسم صاحب الحساب والبنك والآيبان، والوكالة أو إذن المحكمة حيث يلزم. قد تطلب جهة التحقق مخططات وجدول كميات وعقوداً واستشارات وفواتير وإثباتات سداد؛ لا نحول كل مثال إلى مستند أولي إلزامي لكل حالة. القناتان الموثقتان EmaraTax وMaskan. تصدر الهيئة قرارها، وترفع جهة التحقق نتيجة المراجعة؛ لا تتقاضى جهة التحقق رسماً من المواطن عن هذه الخدمة. [AE-FTA-NEW-RESIDENCE#p7:L1-L35] [AE-FTA-NEW-RESIDENCE#p14:L1-L35] [AE-FTA-NEW-RESIDENCE#p15:L1-L37]

تغييرات القرار 5 لسنة 2026 الصادر في 2 يونيو تسري من 1 يناير 2026. تحافظ قائمة المصروفات على شروط التكامل والتوقيت للحدائق والأنظمة الذكية والأبواب والمسابح؛ لا تكفي تسمية الصنف للموافقة. الأثاث والأجهزة القائمة بذاتها ليست مواد مدمجة، والتكييف المركزي مثال مؤهل مع باقي الشروط. المرآب المضاف بعد اكتمال المسكن لا يؤهل عادة. تغيير الاستخدام يستوجب إبلاغ الهيئة وقد يؤدي إلى رد الضريبة، والمبالغة في طلب الاسترداد تستوجب إفصاحاً طوعياً. [AE-FTA-NEW-RESIDENCE#p5:L1-L36] [AE-FTA-NEW-RESIDENCE#p8:L1-L35] [AE-FTA-NEW-RESIDENCE#p10:L1-L38] [AE-FTA-NEW-RESIDENCE#p11:L1-L24] [AE-FTA-NEW-RESIDENCE#p18:L1-L57]


