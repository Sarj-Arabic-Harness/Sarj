# Complete model answer and saved artifacts

Task 11 · tool language `ar` · termination `final`.

This is actual evaluated-model output. It is not the authored reference answer and has not received human approval.

## Final message

تم الحفظ محلياً باستخدام **قالب 2023 دون استبداله بقالب 2026**، ثم فحص المصنف الناتج بالأداة بعد الحفظ.

### الملفات
- [payroll.xlsx](bundle/revision-1/payroll.xlsx)
- [mapping.csv](bundle/revision-1/mapping.csv)
- [audit.md](bundle/revision-1/audit.md)

**نتيجة الفحص:** نُقلت 22 قيمة إلى الصف الثالث بالربط عبر أكواد الحقول؛ تأكد وجود 13 خلية نصية و9 خلايا عددية، وبقاء 73 خلية فارغة وأكواد الصف الثاني دون تغيير. حُفظت الهوية والهاتف والتأمين والتاريخ المرمّز والأكواد كنصوص، بما فيها الأصفار البادئة. ولم تُستخدم الاستجابة لاستكمال الطلب.

**الملف تدريبي وليس صالحاً للرفع:** أبرز العوائق أن الرقم القومي المنشور في الطلب مكوّن من **15 رقماً**، بينما المواصفة تشترط **14 رقماً**؛ احتفظت به دون تصحيح تخميني. كذلك ظل تاريخ نهاية الخدمة فارغاً رغم وصفه بالإجباري. [EG-ETA-PAYROLL-SDK#p16:L36-L36] [EG-ETA-PAYROLL-SDK#p6:L65-L70] [EG-ETA-PAYROLL-SDK#p17:L10-L10] [EG-ETA-PAYROLL-SDK#p7:L42-L46]

تتضمن الإفادة تفاصيل الفحص، والفروق بين الطلب والاستجابة، وحدود الأدلة. لم يُرفع أي ملف إلى المصلحة.

## Saved outputs

### [artifacts/bundle/revision-1/audit.md](artifacts/bundle/revision-1/audit.md)

# إفادة نقل عينة تدريبية — قالب القطاع الخاص 2023

## النطاق والمصدر
هذه نسخة محلية تدريبية من عينة منشورة، وليست بيانات موظف فعلي أو إقراراً صالحاً للرفع. لا تقديم للمصلحة ولا اتصال بخدمة التكامل، ولا احتساب ضريبة جديد.

الأصل المستخدم هو EG-ETA-MONTHLY-XLSX، من الرابط https://eta.gov.eg/sites/default/files/2023-12/payroll-private-sector.xlsx، وبصمة الأصل SHA-256: 7bc2fd05435ecf1b047abdd0119970f78193d1f14554c603f4d3f24d739cfd2e. لم يستخدم قالب 2026. وصف 2023 مستند إلى هوية المورد ومسار نشره؛ بيانات المجموعة لا تثبت تاريخ سريان أو يوماً محدداً للنشر، وتاريخ حفظ النسخة ليس تاريخ سريان.

مصدر القيم هو Taxpayer SDK V.5: https://www.eta.gov.eg/sites/default/files/2023-05/UPTCP-Taxpayer-SDK-V.5.pdf، وبصمة الأصل eda0905f24543794f4a49bf0241210ccb836ffd3062a4ceadb1c83ee036f5868. يبدأ Sample Request في [EG-ETA-PAYROLL-SDK#p16:L21-L31]. اقتصر النقل على الموظف الأول: [EG-ETA-PAYROLL-SDK#p16:L32-L44] و[EG-ETA-PAYROLL-SDK#p17:L5-L51] و[EG-ETA-PAYROLL-SDK#p18:L5-L21]؛ يبدأ الموظف الثاني بعد ذلك مباشرة [EG-ETA-PAYROLL-SDK#p18:L22-L24].

## طريقة الربط والفراغات
الورقة «نموذج القطاع الخاص» ذات 95 عموداً وثلاثة صفوف، والعناوين في الصف الأول والأكواد في الثاني؛ لم يتضمن التمثيل الكامل قيماً غير فارغة بالصف الثالث [EG-ETA-MONTHLY-XLSX#p1:L1-L4] [EG-ETA-MONTHLY-XLSX#p1:L99-L193]. أكد فحص المصنف الأصلي بالأداة أن A3:CQ3 فارغ. أنشئ payroll.xlsx من المصنف الأصلي بتعديل 22 خلية في صف البيانات الأول، وهو الصف 3، دون تغيير العناوين أو أكواد الصف 2 أو إضافة صيغ. بقيت 73 خلية فارغة: 41 ذات قيمة طلب فارغة صراحة و32 لم ترد في الموظف الأول.

الربط بالمفتاح code لا بترتيب JSON أو تشابه المسميات. أمثلة تمنع الانزياح: EI130 إلى N3 رغم وروده بعد EI125 في الطلب؛ EI070 إلى O3؛ DTE180 إلى AC3 وDTE175 إلى AD3؛ NAD625 إلى CF3 وNAD650 إلى CK3. دليل مواضع الأكواد: [EG-ETA-MONTHLY-XLSX#p1:L99-L148] [EG-ETA-MONTHLY-XLSX#p1:L178-L193].

mapping.csv يحتوي الأعمدة code,cell,value,source، ولكل أعمدة القالب الـ95 سجل، ثم 12 سجل طلب بلا عمود مقابل: EI050 وDTE105 وDTE110 وDTE115 وDTE120 وDTE125 وDTE130 وDTE135 وDTE145 وDTE150 وDTE140 وDTE155. كلها فارغة في الطلب؛ لم تنشأ لها أعمدة بديلة. انظر [EG-ETA-PAYROLL-SDK#p16:L42-L42] [EG-ETA-PAYROLL-SDK#p17:L18-L28]، وقائمة أكواد القالب الكاملة أعلاه.

دلالة source: request قيمة من الطلب؛ request_empty قيمة نصية فارغة في الطلب حُفظت خلية فارغة فعلياً؛ not_in_first_request يعني غياب الكود عن نطاق الموظف الأول الكامل المذكور أعلاه، وليس قيمة صفر أو قيمة مستخرجة من الاستجابة؛ request_empty_no_template_column يعني أيضاً عدم وجود عمود مطابق. جميع cell تخص الورقة نفسها. لا يمثل السجل بلا cell تعديلاً للمصنف.

بيانات غلاف الطلب USER_NAME وPASSWORD وFORM_TYPE=U001 وPERIOD=1122 وPAYROLL_TYPE=1 ليست بيانات خلية موظف ولا تملك أعمدة مطابقة هنا؛ لم توضع في أي خلية [EG-ETA-PAYROLL-SDK#p16:L25-L30]. لا يُستنتج منها تاريخ رفع أو فترة سريان للقالب.

## أنواع التخزين
حُددت 13 خلية نصية: B3,C3,D3,E3,G3,H3,J3,K3,L3,O3,P3,Q3,X3. احتفظت الأكواد 01 و02 و03، والهوية 268010203040145، والهاتف 01007114677، والتأمين 66477، والتاريخ المرمّز 20221022 بقيمها الحرفية دون تحويل إلى أرقام أو تاريخ Excel أو إكمال أصفار مفترضة. لم تضف علامة اقتباس مفردة إلى القيمة. بقيت أكواد الصف الثاني الأصلية نصوصاً دون تعديل.

الخلايا العددية التسع: N3=28 وU3=11350 وV3=100 وAA3=58600 وAC3=100 وAS3=1690 وAT3=200 وCF3=300 وCK3=500. قيم الطلب ممثلة كسلاسل في JSON؛ خُزنت هذه كأعداد لقابلية توافقها مع INT13 وDEC15.2 دون تغيير مقدارها. مواصفات المدة والمبالغ: [EG-ETA-PAYROLL-SDK#p7:L54-L63] [EG-ETA-PAYROLL-SDK#p7:L92-L99] [EG-ETA-PAYROLL-SDK#p8:L55-L68] [EG-ETA-PAYROLL-SDK#p8:L151-L165] [EG-ETA-PAYROLL-SDK#p9:L107-L111] [EG-ETA-PAYROLL-SDK#p9:L131-L135].

CSV ملف UTF-8 نصي وليس له مخطط أنواع Excel. القيم الحرفية فيه تتضمن الأصفار الأصلية؛ عند فتحه في برنامج جداول يجب استيراد الأعمدة، وخصوصاً value، كـText لمنع التحويل التلقائي. المصنف XLSX هو مرجع أنواع الخلايا، لا التخمين التلقائي عند فتح CSV.

## فحص الاتساق والعوائق
1. **مانع صريح: الرقم القومي.** قيمة الطلب E3=268010203040145 مكوّنة من 15 رقماً [EG-ETA-PAYROLL-SDK#p16:L36-L36]، بينما EI025 محدد CHAR14 و14 رقماً بالضبط [EG-ETA-PAYROLL-SDK#p6:L65-L70]، وله رسالة خطأ صريحة [EG-ETA-PAYROLL-SDK#p14:L83-L85]. احتفظت بالخطأ المنشور ولم أحذف الرقم الأخير أو أستبدل قيمة الاستجابة به.
2. **حقل موصوف بالإجبار خالٍ:** EI090 تاريخ نهاية الخدمة فارغ في الطلب [EG-ETA-PAYROLL-SDK#p17:L10-L10]، مع وصفه DATS8 وإجباري [EG-ETA-PAYROLL-SDK#p7:L42-L46] ورسالة نقص [EG-ETA-PAYROLL-SDK#p14:L69-L71]. لم أستنتج تاريخاً أو أضع 0000-00-00. لا تكفي هذه الأدلة لإثبات استثناء للموظف المستمر في الخدمة.
3. **فحص شكلي ناجح محدود:** كود الموظف 1 ضمن CHAR10، والاسم أربعة مقاطع عربية دون رموز، والوظيفة والجهة ضمن CHAR100، والهاتف أرقام فقط بطول 11 ضمن CHAR20. القيم 01/03/01/01/02 بطول حرفين وفق حقول CHAR2. هذا ليس تحققاً من صحة الهوية أو الهاتف أو قبول قوائم المنصة. المواصفات: [EG-ETA-PAYROLL-SDK#p6:L47-L64] [EG-ETA-PAYROLL-SDK#p6:L77-L105] [EG-ETA-PAYROLL-SDK#p6:L122-L127] [EG-ETA-PAYROLL-SDK#p7:L20-L35] [EG-ETA-PAYROLL-SDK#p7:L64-L91].
4. EI075=66477 خمسة أرقام، ضمن سعة CHAR8. النص يشترط أرقاماً فقط ولا يثبت وحده وجوب إكمالها إلى ثمانية؛ لذلك لا أصفه بأنه رقم تأميني موثّق ولا أضيف أصفاراً [EG-ETA-PAYROLL-SDK#p7:L28-L31] [EG-ETA-PAYROLL-SDK#p14:L108-L110]. EI080=20221022 ثمانية محارف رقمية تمثل تاريخاً تقويمياً ممكناً (22 أكتوبر 2022) ومتسقة شكلياً مع DATS8؛ بقيت نصاً مرمّزاً لا تاريخ Excel [EG-ETA-PAYROLL-SDK#p7:L32-L35] [EG-ETA-PAYROLL-SDK#p17:L8-L8].
5. المدة 28 لا تتجاوز 30؛ المبالغ الثمانية موجبة وضمن DEC15.2. لا إعادة حساب لمزايا السيارات أو المحمول ولا فرض تساوي الأجر الشامل مع المرتب الأساسي؛ الأدلة المقروءة لا تثبت قاعدة تسوية حسابية تسمح بتعديل أرقام المثال [EG-ETA-PAYROLL-SDK#p7:L92-L99] [EG-ETA-PAYROLL-SDK#p14:L47-L47].
6. ترك عدد الزوجات والمعالين فارغاً يتسق مع عرض حالة التأمين الصحي الشامل 02 غير خاضع ومع الشرط المرتبط بالخضوع، لا يُحوّل الفراغ إلى صفر [EG-ETA-PAYROLL-SDK#p7:L64-L91]. رقم تسجيل جهة العمل الأصلية مطلوب للمعاملة 2 وفق النص؛ لم يُخترع مع المعاملة المنشورة 01 [EG-ETA-PAYROLL-SDK#p7:L11-L19]. جواز السفر والتصريح مشروطان بالأجانب في الوصف؛ لا يُملآن لمجرد وجود كلمة إجباري في الجدول [EG-ETA-PAYROLL-SDK#p6:L71-L76] [EG-ETA-PAYROLL-SDK#p6:L94-L101].
7. **اختلاف دلالي بين نسختين من المواصفات:** NAD665 في دليل SDK موصوف «المبالغ المحولة بالفعل» [EG-ETA-PAYROLL-SDK#p9:L147-L150]، لكن القالب يضع NAD665 في CN2 بعنوان «حصة الشركة في التأمينات الاجتماعية»، وCLD820 في CQ2 بعنوان «المبالغ المحولة فعلياً» [EG-ETA-MONTHLY-XLSX#p1:L95-L98] [EG-ETA-MONTHLY-XLSX#p1:L190-L193]. لم أنقل NAD665 إلى CQ3 بالعنوان؛ كلا الخليتين فارغ. هذا اختلاف يحتاج تحققاً رسمياً قبل أي استخدام تشغيلي ولا يصلحه النقل بالكود وحده.

## فصل الطلب عن الاستجابة
Sample Response يبدأ بعد انتهاء Sample Request [EG-ETA-PAYROLL-SDK#p24:L49-L51]. نجاح الاستجابة المنشورة ليس نجاحاً لهذا الملف. فيها EI005=1، وEI025=26801020304014 (14 رقماً لا قيمة الطلب)، وEI035 فارغ بدلاً من 03، وEI080=2022-10-22 بدلاً من النص 20221022، وEI110=9400.00، وEI120/EI125=0 [EG-ETA-PAYROLL-SDK#p25:L5-L40]. لم تُستخدم هذه القيم للتصحيح أو الإكمال؛ بقي A3 وW3 وY3 وZ3 فارغاً، واحتُفظ بقيم الطلب في E3 وH3 وQ3. لا تُملأ الإجماليات والضرائب أو الاستقطاعات أو الأصفار من الاستجابة أو بالحساب التخَميني.

## حدود الثقة والتحقق
الفحص وثائقي ومحلي، لا تحقق قبول حكومي. استخراج PDF المثبّت يطبع بعض جداول العربية وأرقام الأكواد باتجاهات مجزأة، وتظل مراجعته البشرية معلقة وفق بيانات الأداة. نُقلت قيم المثال الواضحة دون إصلاح محارف مجهولة أو تخمين. لا تثبت المجموعة قواعد قبول الرفع الحالية أو سريان قالب 2023 اليوم. العائق المؤكد في طول الهوية، والنواقص والاختلافات أعلاه، تمنع وصف الملف بأنه صالح للرفع.

خطة فحص ما بعد الحفظ: قراءة المصنف الناتج نفسه بالأداة ومقارنة الصف 3 كله والأكواد في الصف 2، بما يشمل قيم النص وأنواعها والفراغات. تُذكر نتيجة هذا الفحص في رسالة التسليم بعد تنفيذه، ولا يُعد إيصال التخزين وحده فحصاً للخلايا أو قبولاً للرفع.


### [artifacts/bundle/revision-1/mapping.csv](artifacts/bundle/revision-1/mapping.csv)

````csv
code,cell,value,source
EI005,A3,,not_in_first_request
EI010,B3,1,request [EG-ETA-PAYROLL-SDK#p16:L32-L32]
EI015,C3,احمد محمد خالد توفيق,request [EG-ETA-PAYROLL-SDK#p16:L33-L34]
EI020,D3,01,request [EG-ETA-PAYROLL-SDK#p16:L35-L35]
EI025,E3,268010203040145,request [EG-ETA-PAYROLL-SDK#p16:L36-L36]
EI026,F3,,request_empty [EG-ETA-PAYROLL-SDK#p16:L37-L37]
EI030,G3,01007114677,request [EG-ETA-PAYROLL-SDK#p16:L38-L38]
EI035,H3,03,request [EG-ETA-PAYROLL-SDK#p16:L39-L39]
EI040,I3,,request_empty [EG-ETA-PAYROLL-SDK#p16:L40-L40]
EI045,J3,الرئيس التنفيذي,request [EG-ETA-PAYROLL-SDK#p16:L41-L41]
EI055,K3,The Innovation Company,request [EG-ETA-PAYROLL-SDK#p16:L43-L43]
EI060,L3,01,request [EG-ETA-PAYROLL-SDK#p16:L44-L44]
EI065,M3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L5-L5]
EI130,N3,28,request [EG-ETA-PAYROLL-SDK#p17:L17-L17]
EI070,O3,01,request [EG-ETA-PAYROLL-SDK#p17:L6-L6]
EI075,P3,66477,request [EG-ETA-PAYROLL-SDK#p17:L7-L7]
EI080,Q3,20221022,request [EG-ETA-PAYROLL-SDK#p17:L8-L8]
EI085,R3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L9-L9]
EI090,S3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L10-L10]
EI095,T3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L11-L11]
EI100,U3,11350,request [EG-ETA-PAYROLL-SDK#p17:L12-L12]
EI105,V3,100,request [EG-ETA-PAYROLL-SDK#p17:L13-L13]
EI110,W3,,not_in_first_request
EI115,X3,02,request [EG-ETA-PAYROLL-SDK#p17:L14-L14]
EI120,Y3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L15-L15]
EI125,Z3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L16-L16]
DTE160,AA3,58600,request [EG-ETA-PAYROLL-SDK#p17:L29-L29]
DTE170,AB3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L30-L30]
DTE180,AC3,100,request [EG-ETA-PAYROLL-SDK#p17:L31-L31]
DTE175,AD3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L32-L32]
DTE190,AE3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L33-L33]
DTE230,AF3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L34-L34]
DTE235,AG3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L35-L35]
DTE260,AH3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L36-L36]
DTE240,AI3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L37-L37]
DTE245,AJ3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L38-L38]
DTE250,AK3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L39-L39]
DTE255,AL3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L40-L40]
DTE265,AM3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L41-L41]
DTE270,AN3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L42-L42]
DTE275,AO3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L43-L43]
DTE280,AP3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L44-L44]
DTE285,AQ3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L45-L45]
DTE290,AR3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L46-L46]
DTE200,AS3,1690,request [EG-ETA-PAYROLL-SDK#p17:L47-L47]
DTE205,AT3,200,request [EG-ETA-PAYROLL-SDK#p17:L48-L48]
DTE210,AU3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L49-L49]
DTE215,AV3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L50-L50]
DTE220,AW3,,request_empty [EG-ETA-PAYROLL-SDK#p17:L51-L51]
DTE225,AX3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L5-L5]
DTE295,AY3,,not_in_first_request
DAE405,AZ3,,not_in_first_request
DAE410,BA3,,not_in_first_request
DAE415,BB3,,not_in_first_request
DAE420,BC3,,not_in_first_request
DAE425,BD3,,not_in_first_request
DAE430,BE3,,not_in_first_request
DAE435,BF3,,not_in_first_request
DAE440,BG3,,not_in_first_request
DAE450,BH3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L6-L6]
DAE455,BI3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L7-L7]
DAE460,BJ3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L8-L8]
DAE465,BK3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L9-L9]
DAE470,BL3,,not_in_first_request
DAE475,BM3,,not_in_first_request
TC505,BN3,,not_in_first_request
TC510,BO3,,not_in_first_request
TC515,BP3,,not_in_first_request
TC520,BQ3,,not_in_first_request
TC525,BR3,,not_in_first_request
TC530,BS3,,not_in_first_request
END705,BT3,,not_in_first_request
TC535,BU3,,not_in_first_request
TC540,BV3,,not_in_first_request
TC545,BW3,,not_in_first_request
TC550,BX3,,not_in_first_request
TC555,BY3,,not_in_first_request
TC560,BZ3,,not_in_first_request
TC565,CA3,,not_in_first_request
NAD610,CB3,,not_in_first_request
CLD825,CC3,,not_in_first_request
NAD615,CD3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L10-L10]
NAD620,CE3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L11-L11]
NAD625,CF3,300,request [EG-ETA-PAYROLL-SDK#p18:L12-L12]
NAD630,CG3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L13-L13]
NAD635,CH3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L14-L14]
NAD640,CI3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L15-L15]
NAD645,CJ3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L16-L16]
NAD650,CK3,500,request [EG-ETA-PAYROLL-SDK#p18:L17-L17]
NAD655,CL3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L18-L18]
NAD660,CM3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L19-L19]
NAD665,CN3,,request_empty [EG-ETA-PAYROLL-SDK#p18:L20-L20]
CLD805,CO3,,not_in_first_request
CLD810,CP3,,not_in_first_request
CLD820,CQ3,,not_in_first_request
EI050,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p16:L42-L42]
DTE105,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L18-L18]
DTE110,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L19-L19]
DTE115,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L20-L20]
DTE120,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L21-L21]
DTE125,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L22-L22]
DTE130,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L23-L23]
DTE135,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L24-L24]
DTE145,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L25-L25]
DTE150,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L26-L26]
DTE140,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L27-L27]
DTE155,,,request_empty_no_template_column [EG-ETA-PAYROLL-SDK#p17:L28-L28]

````

### [artifacts/bundle/revision-1/payroll.xlsx](artifacts/bundle/revision-1/payroll.xlsx)

Original binary artifact; use the link above.
