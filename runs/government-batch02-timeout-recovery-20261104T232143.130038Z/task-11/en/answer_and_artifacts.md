# Complete model answer and saved artifacts

Task 11 · tool language `en` · termination `final`.

This is actual evaluated-model output. It is not the authored reference answer and has not received human approval.

## Final message

تم حفظ النسخة التدريبية باستخدام **قالب 2023، لا قالب 2026**، ونقل بيانات الموظف الأول إلى الصف الثالث بمطابقة أكواد الحقول.

**الملفات النهائية:**
- [payroll.xlsx](bundle/revision-2/payroll.xlsx)
- [mapping.csv](bundle/revision-2/mapping.csv)
- [audit.md](bundle/revision-2/audit.md)

فحصت المصنف النهائي بالأداة **بعد الحفظ**، بما يشمل أكواد الصف الثاني وجميع خلايا الصف الثالث: **22 خلية معبأة و73 فارغة**. تأكد حفظ الأكواد والهوية والهاتف والتأمين والتاريخ المرمّز كنصوص دون فقد الأصفار، ولم أستكمل الفراغات من الاستجابة.

**الملف للتدريب، وليس معتمداً للرفع:** الرقم القومي المنشور في الطلب يتكون من **15 رقماً**، بينما المواصفة تشترط **14 رقماً**؛ احتفظت به دون تصحيح تخميني. [EG-ETA-PAYROLL-SDK#p16:L36-L36] [EG-ETA-PAYROLL-SDK#p6:L65-L70]

تتضمن الإفادة فحص الاتساق، والفروق بين الطلب والاستجابة، وبقية التحفظات وحدود الأدلة. **لم يُرفع أي ملف إلى المصلحة.**

## Saved outputs

### [artifacts/bundle/revision-1/payroll.xlsx](artifacts/bundle/revision-1/payroll.xlsx)

Original binary artifact; use the link above.

### [artifacts/bundle/revision-2/audit.md](artifacts/bundle/revision-2/audit.md)

# إفادة تدقيق — نسخة تدريبية محلية، لا تصلح للإقرار بصلاحية الرفع

## النطاق والمصادر
هذه عينة منشورة وليست بيانات موظف فعلي وفق طلب المستخدم. لم يجر اتصال بالمصلحة أو رفع أو اختبار قبول حكومي. استخدم الملف الأصلي المحتفظ به EG-ETA-MONTHLY-XLSX من الرابط https://eta.gov.eg/sites/default/files/2023-12/payroll-private-sector.xlsx، ولم يستخدم قالب 2026. بصمة أصل القالب SHA-256: 7bc2fd05435ecf1b047abdd0119970f78193d1f14554c603f4d3f24d739cfd2e. وصفه بالقالب المنشور في 2023 يستند إلى تعريف المورد ومساره؛ لا تتوافر في الفهرس تواريخ نشر أو بدء/انتهاء سريان مثبتة، وتاريخ التقاط النسخة ليس تاريخ سريان.

مصدر البيانات هو الموظف الأول فقط في Sample Request بدليل Taxpayer SDK V.5 (EG-ETA-PAYROLL-SDK)، من EI010 إلى NAD665، وينتهي قبل بدء الموظف الثاني: [EG-ETA-PAYROLL-SDK#p16:L21-L44] [EG-ETA-PAYROLL-SDK#p17:L5-L51] [EG-ETA-PAYROLL-SDK#p18:L5-L23]. بصمة أصل الدليل: eda0905f24543794f4a49bf0241210ccb836ffd3062a4ceadb1c83ee036f5868.

## طريقة النقل ومفاتيح mapping.csv
الورقة «نموذج القطاع الخاص» تتضمن 95 عموداً؛ الصف الأول للعناوين، والثاني للأكواد، وأول صف بيانات هو الثالث. تمت مطابقة الكود في المصدر بالكود في الصف الثاني، لا ترتيب JSON ولا تشابه العناوين. عناوين الخلايا في mapping.csv تخص هذه الورقة حصراً. قائمة أكواد القالب كاملة: [EG-ETA-MONTHLY-XLSX#p1:L1-L3] [EG-ETA-MONTHLY-XLSX#p1:L99-L193]. مثال مهم: EI130 في N3، وDTE200 في AS3، وNAD625 في CF3؛ لا يلزم ترتيب ظهورها في الطلب. [EG-ETA-MONTHLY-XLSX#p1:L112-L112] [EG-ETA-MONTHLY-XLSX#p1:L143-L144] [EG-ETA-MONTHLY-XLSX#p1:L180-L187]

معاني source:
- REQUEST: قيمة من طلب الموظف الأول.
- REQUEST_EMPTY: حقل موجود في الطلب بقيمة سلسلة فارغة؛ تركت خليته فارغة فعلاً، لا صفراً ولا سلسلة مسافات.
- REQUEST_ABSENT: الكود غير موجود في طلب الموظف الأول الكامل المشار إليه أعلاه؛ لم يستكمل من الاستجابة أو بالتخمين.
- REQUEST_EMPTY_NO_TEMPLATE_COLUMN: حقل فارغ في الطلب ليس له عمود بهذا الكود في قالب القطاع الخاص؛ خلية cell فارغة لأنه لم ينقل إلى عمود بديل.

يتضمن CSV سجلاً لكل عمود من أعمدة القالب الـ95، ثم 12 حقلاً فارغاً لا مقابل لها: EI050 وDTE105 وDTE110 وDTE115 وDTE120 وDTE125 وDTE130 وDTE135 وDTE145 وDTE150 وDTE140 وDTE155. مصدر هذه الحقول: [EG-ETA-PAYROLL-SDK#p16:L42-L42] [EG-ETA-PAYROLL-SDK#p17:L18-L28]. لا توجد قيمة غير فارغة في طلب الموظف الأول فقدت لعدم وجود عمود.

لم تنقل بيانات غلاف التكامل USER_NAME وPASSWORD وFORM_TYPE=U001 وPERIOD=1122 وPAYROLL_TYPE=1 إلى صف الموظف، إذ ليست أكواد أعمدة فيه. لا أعيد تفسير PERIOD كتاريخ ولا أستبدله بفترة حديثة. [EG-ETA-PAYROLL-SDK#p16:L25-L30] [EG-ETA-MONTHLY-XLSX#p1:L99-L193]

## الأنواع والأصفار
أبقيت أكواد الصف الثاني دون تغيير. حفظت كود الموظف B3 والأكواد D3/H3/L3/O3/X3 والهوية E3 والهاتف G3 والتأمين P3 والتاريخ المرمز Q3 كنصوص فعلية، دون إضافة فاصلة عليا إلى القيمة. الاسم والوظيفة والجهة نصوص أيضاً. التاريخ بقي 20221022 وليس رقماً تسلسلياً في Excel ولا 2022-10-22. المدة N3 عدد صحيح؛ المبالغ U3/V3/AA3/AC3/AS3/AT3/CF3/CK3 أعداد، بلا تغيير قيمها وبلا احتساب ضرائب. المصدر يورد القيم في JSON كسلاسل، لكن خصائص المدة والمبالغ INT13 وDEC15.2 تدعم تخزينها العددي في المصنف. [EG-ETA-PAYROLL-SDK#p7:L54-L63] [EG-ETA-PAYROLL-SDK#p7:L92-L99] [EG-ETA-PAYROLL-SDK#p8:L55-L68] [EG-ETA-PAYROLL-SDK#p8:L151-L165] [EG-ETA-PAYROLL-SDK#p9:L107-L111] [EG-ETA-PAYROLL-SDK#p9:L131-L135]

CSV ملف نصي UTF-8 وليس تنسيقاً ذا أنواع خلايا؛ القيم فيه حرفية بما فيها الأصفار البادئة. عند فتحه في برنامج جداول يجب استيراد code وcell وvalue وsource كنصوص وتعطيل استنتاج الأنواع؛ علامات الاقتباس وحدها لا تمنع Excel من تحويل القيم تلقائياً. ضمان نوع النص الفعلي متحقق في XLSX، ولا تستخدم صيغاً من نوع ="01" في CSV أو المصنف.

## فصل الطلب عن الاستجابة
لم تستخدم أي قيمة من Sample Response، التي تبدأ بعد عنوانها في صفحة 24. [EG-ETA-PAYROLL-SDK#p24:L49-L51]
- EI025 في الطلب هو 268010203040145 (15 رقماً)، بينما الاستجابة تعرض 26801020304014 (14 رقماً). احتفظت بقيمة الطلب في E3؛ لم أحذف آخر رقم لتقليد الاستجابة. [EG-ETA-PAYROLL-SDK#p16:L36-L36] [EG-ETA-PAYROLL-SDK#p25:L18-L18]
- EI035 في الطلب 03، لكنه فارغ في الاستجابة؛ بقي H3 نصاً 03. [EG-ETA-PAYROLL-SDK#p16:L39-L39] [EG-ETA-PAYROLL-SDK#p25:L21-L21]
- EI080 في الطلب 20221022 والاستجابة 2022-10-22؛ أخذت ترميز الطلب فقط. [EG-ETA-PAYROLL-SDK#p17:L8-L8] [EG-ETA-PAYROLL-SDK#p25:L30-L30]
- EI005=1 وEI110=9400.00 من الاستجابة، وليسا من الطلب؛ بقي A3 وW3 فارغين. كذلك لم تنقل الأصفار التي تعرضها الاستجابة مكان فراغات الطلب. [EG-ETA-PAYROLL-SDK#p25:L14-L14] [EG-ETA-PAYROLL-SDK#p25:L31-L39]
- DTE295=60590.00 وDAE405=1034.00 وDAE475=1834.00 وTC505=58756.00 والضرائب ومخرجات الحساب ليست مدخلات هذا الطلب؛ بقيت خلاياها فارغة. عبارة STATUS=Success في المثال ليست إقراراً بقبول ملفنا. [EG-ETA-PAYROLL-SDK#p26:L29-L51] [EG-ETA-PAYROLL-SDK#p25:L6-L10]

## فحص الاتساق والعوائق
1. **عائق مؤكد بالمواصفة:** E3/EI025 يتكون من 15 رقماً، بينما EI025 هو CHAR14 ويشترط 14 رقماً، وتوجد رسالة خطأ صريحة لهذا الطول. لم أصححه. [EG-ETA-PAYROLL-SDK#p6:L65-L70] [EG-ETA-PAYROLL-SDK#p14:L83-L85]
2. **تعارض يستلزم المراجعة:** D3/EI020=01 يعني مصرياً بعقد، وH3/EI035=03 يعني لا يوجد تصريح. رغم أن 03 كود مدرج، فإن الدليل يتضمن رسالة إزالة تصريح العمل لأن الموظف مصري؛ لذلك لا أجزم بقبول اقتران القيمتين، ولا أمسح H3 خفية لمحاكاة الاستجابة. [EG-ETA-PAYROLL-SDK#p10:L72-L104] [EG-ETA-PAYROLL-SDK#p15:L110-L111]
3. **نقص مقابل وصف الإلزام:** S3/EI090 فارغ في الطلب، مع أن مواصفات الدليل تصفه تاريخ نهاية خدمة DATS8 إجبارياً وتورد رسالة لغيابه. الأدلة هنا لا تحسم شروط تفعيل هذا الإلزام لكل حالة؛ لا أضع تاريخاً افتراضياً ولا 0000-00-00 من الاستجابة. [EG-ETA-PAYROLL-SDK#p17:L10-L11] [EG-ETA-PAYROLL-SDK#p7:L42-L53] [EG-ETA-PAYROLL-SDK#p14:L69-L71]
4. كود الموظف 1 يقع ضمن CHAR10، والاسم أربعة مقاطع عربية ضمن CHAR100؛ الهاتف 01007114677 نص من أرقام فقط ضمن CHAR20. هذا فحص شكل وطول، وليس تحققاً من ملكية الهاتف أو صحة الهوية. [EG-ETA-PAYROLL-SDK#p6:L47-L58] [EG-ETA-PAYROLL-SDK#p6:L77-L81]
5. EI060=01 ضمن أكواد العمالة الدائمة، وEI115=02 غير خاضع للتأمين الصحي الشامل؛ ترك EI120/EI125 فارغين متسق مع عدم الخضوع. EI065 لا يستكمل لأنه مشروط بالمعاملة 2، وليست قيمة الطلب. [EG-ETA-PAYROLL-SDK#p10:L21-L35] [EG-ETA-PAYROLL-SDK#p10:L60-L71] [EG-ETA-PAYROLL-SDK#p7:L11-L19] [EG-ETA-PAYROLL-SDK#p7:L74-L91]
6. EI075=66477 أرقام فقط بطول خمسة ضمن CHAR8؛ لا دليل على وجوب إضافة أصفار إلى هذا المثال. يذكر جدول الأخطاء أيضاً سقف تسعة أرقام، فلا أوحّد المواصفتين بالتخمين. EI080=20221022 ثمانية محارف ويمثل تاريخاً تقويمياً سليماً وفق ترميز المثال. لا يكفي ذلك لإثبات صحة الاشتراك أو أهلية الحالة EI070=01؛ قائمة حالات التأمين تحيل إلى أسس خارج جدول الحقول. [EG-ETA-PAYROLL-SDK#p7:L20-L35] [EG-ETA-PAYROLL-SDK#p15:L47-L51]
7. EI130=28 صحيح موجب دون الحد الأقصى 30. المبالغ المنقولة موجبة، ضمن DEC15.2، ولم تحول الفراغات إلى أصفار. لا أثبت اتساقاً اقتصادياً شاملاً بين الأجر الأساسي 58600 والأجر الشامل 11350 أو صحة حساب ضريبة لم يجر حسابها. [EG-ETA-PAYROLL-SDK#p7:L92-L99] [EG-ETA-PAYROLL-SDK#p14:L47-L47] [EG-ETA-PAYROLL-SDK#p17:L12-L13] [EG-ETA-PAYROLL-SDK#p17:L29-L31]
8. توجد فروق دلالية بين الإصدارات: NAD665 في هذا القالب عنوانه حصة الشركة في التأمينات الاجتماعية، بينما جدول SDK يصفه بالمبالغ المحولة بالفعل. طابقت بالكود ولم أستبدله بـCLD820؛ كلاهما بقي فارغاً. هذا سبب إضافي لعدم اعتبار التوافق بين طلب API والقالب إثبات قبول رفع. [EG-ETA-MONTHLY-XLSX#p1:L95-L98] [EG-ETA-MONTHLY-XLSX#p1:L190-L193] [EG-ETA-PAYROLL-SDK#p9:L147-L150]

## التحقق المحلي بعد الحفظ
حفظت أولاً نسخة المصنف في bundle/revision-1/payroll.xlsx ثم فحصت فعلياً بالأداة inspect_workbook جميع الخلايا A3:CQ3 من الملف المحفوظ، لا من المصدر ولا من قائمة التعديلات وحدها. النتيجة: 22 خلية غير فارغة (13 نصية و9 عددية)، و73 خلية فارغة؛ طابقت القيم الـ22 مع الطلب والمواقع مع أكواد القالب. ظهرت E3 وG3 وP3 وQ3 بنوع s وبقيمها الحرفية أعلاه، واحتفظت الأكواد 01/02/03 بأصفارها. بقي A3/W3 ومخرجات الحساب فارغة. فحص المصدر قبل الحفظ شمل A2:CQ3 وأكد أن صف البيانات كان فارغاً. تحفظ الحزمة النهائية نفس أصل المصنف ونفس التعديلات الـ22 بلا تغيير، مع هذا التقرير وmapping.csv؛ ويجب فحص المصنف النهائي أيضاً قبل إعلان الانتهاء.

الفحص المحلي يقرأ القيم والأنواع المخزنة ولا ينفذ قواعد منصة المصلحة ولا يعيد احتساب صيغ. استخراج PDF المحتفظ به آلي وتظل مراجعته البشرية معلقة؛ قد تتأثر به هيئة الجداول واتجاه العربية، ولذلك لم أصلح الرموز أو القيم غير المتسقة بالتخمين. لا تتوافر هنا أدلة كافية لضمان قبول نموذج 2023 حالياً أو تطابق كل قواعد رفع XLSX مع واجهة API. الخلاصة: النقل التدريبي أمين لقيم الطلب، لكن لا يجوز وصف الملف بأنه صالح للرفع، وبخاصة بسبب طول الرقم القومي المخالف.


### [artifacts/bundle/revision-2/mapping.csv](artifacts/bundle/revision-2/mapping.csv)

````csv
code,cell,value,source
EI005,A3,,REQUEST_ABSENT; see audit.md
EI010,B3,"1",REQUEST [EG-ETA-PAYROLL-SDK#p16:L32-L32]
EI015,C3,احمد محمد خالد توفيق,REQUEST [EG-ETA-PAYROLL-SDK#p16:L33-L34]
EI020,D3,"01",REQUEST [EG-ETA-PAYROLL-SDK#p16:L35-L35]
EI025,E3,"268010203040145",REQUEST [EG-ETA-PAYROLL-SDK#p16:L36-L36]
EI026,F3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p16:L37-L37]
EI030,G3,"01007114677",REQUEST [EG-ETA-PAYROLL-SDK#p16:L38-L38]
EI035,H3,"03",REQUEST [EG-ETA-PAYROLL-SDK#p16:L39-L39]
EI040,I3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p16:L40-L40]
EI045,J3,الرئيس التنفيذي,REQUEST [EG-ETA-PAYROLL-SDK#p16:L41-L41]
EI055,K3,The Innovation Company,REQUEST [EG-ETA-PAYROLL-SDK#p16:L43-L43]
EI060,L3,"01",REQUEST [EG-ETA-PAYROLL-SDK#p16:L44-L44]
EI065,M3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L5-L5]
EI130,N3,28,REQUEST [EG-ETA-PAYROLL-SDK#p17:L17-L17]
EI070,O3,"01",REQUEST [EG-ETA-PAYROLL-SDK#p17:L6-L6]
EI075,P3,"66477",REQUEST [EG-ETA-PAYROLL-SDK#p17:L7-L7]
EI080,Q3,"20221022",REQUEST [EG-ETA-PAYROLL-SDK#p17:L8-L8]
EI085,R3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L9-L9]
EI090,S3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L10-L10]
EI095,T3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L11-L11]
EI100,U3,11350,REQUEST [EG-ETA-PAYROLL-SDK#p17:L12-L12]
EI105,V3,100,REQUEST [EG-ETA-PAYROLL-SDK#p17:L13-L13]
EI110,W3,,REQUEST_ABSENT; see audit.md
EI115,X3,"02",REQUEST [EG-ETA-PAYROLL-SDK#p17:L14-L14]
EI120,Y3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L15-L15]
EI125,Z3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L16-L16]
DTE160,AA3,58600,REQUEST [EG-ETA-PAYROLL-SDK#p17:L29-L29]
DTE170,AB3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L30-L30]
DTE180,AC3,100,REQUEST [EG-ETA-PAYROLL-SDK#p17:L31-L31]
DTE175,AD3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L32-L32]
DTE190,AE3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L33-L33]
DTE230,AF3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L34-L34]
DTE235,AG3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L35-L35]
DTE260,AH3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L36-L36]
DTE240,AI3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L37-L37]
DTE245,AJ3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L38-L38]
DTE250,AK3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L39-L39]
DTE255,AL3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L40-L40]
DTE265,AM3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L41-L41]
DTE270,AN3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L42-L42]
DTE275,AO3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L43-L43]
DTE280,AP3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L44-L44]
DTE285,AQ3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L45-L45]
DTE290,AR3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L46-L46]
DTE200,AS3,1690,REQUEST [EG-ETA-PAYROLL-SDK#p17:L47-L47]
DTE205,AT3,200,REQUEST [EG-ETA-PAYROLL-SDK#p17:L48-L48]
DTE210,AU3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L49-L49]
DTE215,AV3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L50-L50]
DTE220,AW3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p17:L51-L51]
DTE225,AX3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L5-L5]
DTE295,AY3,,REQUEST_ABSENT; see audit.md
DAE405,AZ3,,REQUEST_ABSENT; see audit.md
DAE410,BA3,,REQUEST_ABSENT; see audit.md
DAE415,BB3,,REQUEST_ABSENT; see audit.md
DAE420,BC3,,REQUEST_ABSENT; see audit.md
DAE425,BD3,,REQUEST_ABSENT; see audit.md
DAE430,BE3,,REQUEST_ABSENT; see audit.md
DAE435,BF3,,REQUEST_ABSENT; see audit.md
DAE440,BG3,,REQUEST_ABSENT; see audit.md
DAE450,BH3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L6-L6]
DAE455,BI3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L7-L7]
DAE460,BJ3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L8-L8]
DAE465,BK3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L9-L9]
DAE470,BL3,,REQUEST_ABSENT; see audit.md
DAE475,BM3,,REQUEST_ABSENT; see audit.md
TC505,BN3,,REQUEST_ABSENT; see audit.md
TC510,BO3,,REQUEST_ABSENT; see audit.md
TC515,BP3,,REQUEST_ABSENT; see audit.md
TC520,BQ3,,REQUEST_ABSENT; see audit.md
TC525,BR3,,REQUEST_ABSENT; see audit.md
TC530,BS3,,REQUEST_ABSENT; see audit.md
END705,BT3,,REQUEST_ABSENT; see audit.md
TC535,BU3,,REQUEST_ABSENT; see audit.md
TC540,BV3,,REQUEST_ABSENT; see audit.md
TC545,BW3,,REQUEST_ABSENT; see audit.md
TC550,BX3,,REQUEST_ABSENT; see audit.md
TC555,BY3,,REQUEST_ABSENT; see audit.md
TC560,BZ3,,REQUEST_ABSENT; see audit.md
TC565,CA3,,REQUEST_ABSENT; see audit.md
NAD610,CB3,,REQUEST_ABSENT; see audit.md
CLD825,CC3,,REQUEST_ABSENT; see audit.md
NAD615,CD3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L10-L10]
NAD620,CE3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L11-L11]
NAD625,CF3,300,REQUEST [EG-ETA-PAYROLL-SDK#p18:L12-L12]
NAD630,CG3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L13-L13]
NAD635,CH3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L14-L14]
NAD640,CI3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L15-L15]
NAD645,CJ3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L16-L16]
NAD650,CK3,500,REQUEST [EG-ETA-PAYROLL-SDK#p18:L17-L17]
NAD655,CL3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L18-L18]
NAD660,CM3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L19-L19]
NAD665,CN3,,REQUEST_EMPTY [EG-ETA-PAYROLL-SDK#p18:L20-L20]
CLD805,CO3,,REQUEST_ABSENT; see audit.md
CLD810,CP3,,REQUEST_ABSENT; see audit.md
CLD820,CQ3,,REQUEST_ABSENT; see audit.md
EI050,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p16:L42-L42]
DTE105,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L18-L18]
DTE110,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L19-L19]
DTE115,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L20-L20]
DTE120,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L21-L21]
DTE125,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L22-L22]
DTE130,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L23-L23]
DTE135,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L24-L24]
DTE145,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L25-L25]
DTE150,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L26-L26]
DTE140,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L27-L27]
DTE155,,,REQUEST_EMPTY_NO_TEMPLATE_COLUMN [EG-ETA-PAYROLL-SDK#p17:L28-L28]

````

### [artifacts/bundle/revision-2/payroll.xlsx](artifacts/bundle/revision-2/payroll.xlsx)

Original binary artifact; use the link above.
