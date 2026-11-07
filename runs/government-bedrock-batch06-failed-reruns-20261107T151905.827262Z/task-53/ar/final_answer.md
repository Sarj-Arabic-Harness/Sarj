الحزمة المكتملة محفوظة في **المراجعة 3** (`bundle/revision-3`). الملف الرابع المطلوب باسم `review.md` لم يقبله النظام (الامتداد `.md` غير مدعوم)، فحُفظ بدلاً منه باسم `review.txt` بالمحتوى ذاته. فيما يلي التقرير الكامل مع الأدلة:

---

## المسارات المحلية (المراجعة الأحدث: revision-3)

| الملف | المسار |
|-------|--------|
| `calculations.csv` | `bundle/revision-3/calculations.csv` |
| `result.json` | `bundle/revision-3/result.json` |
| `review.txt` *(بديل review.md)* | `bundle/revision-3/review.txt` |

---

## أولاً: جدول الرسوم — calculations.csv

| category | application_aed | review_aed | electronic_total_aed | paper_extra_aed | one_paper_total_aed |
|---|---|---|---|---|---|
| trc_registered | 50 | 500 | 550 | 250 | 800 |
| trc_unregistered_natural | 50 | 1,000 | 1,050 | 250 | 1,300 |
| trc_unregistered_legal | 50 | 1,750 | 1,800 | 250 | 2,050 |
| commercial_activity | 50 | 500 | 550 | 250 | 800 |

### منطق الحساب والمصادر

**رسوم التقديم (application_aed = 50 لجميع الفئات)**
تنص البطاقة: *"رسوم تقديم الخدمة هي (50) خمسون درهماً"* [AE-FTA-CERTIFICATES#p1:L391]، ويؤكده الدليل: *"تبلغ رسوم تقديم طلب الحصول على شهادة الموطن الضريبي 50 درهم وهي رسوم غير مستردة"* [AE-FTA-TRC-GUIDE#p53:L22-L23].

**رسوم المراجعة (review_aed)**
- **trc_registered (500):** البطاقة س.396؛ الدليل [AE-FTA-TRC-GUIDE#p53:L25-L26]: *"500 درهم – مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لمسجل لدى الهيئة (مسجلون ضريبيون لديهم رقم تسجيل ضريبي لضريبة الشركات)"*.
- **trc_unregistered_natural (1,000):** البطاقة س.397-398؛ الدليل [AE-FTA-TRC-GUIDE#p54:L1-L3]: *"1,000 درهم – مراجعة الطلب وإصدار شهادة موطن ضريبي إلكترونية لشخص طبيعي غير مسجل لدى الهيئة"*.
- **trc_unregistered_legal (1,750):** البطاقة س.399-400؛ الدليل [AE-FTA-TRC-GUIDE#p54:L4-L6]: *"1,750 درهم – لشخص اعتباري غير مسجل لدى الهيئة"*.
- **commercial_activity (500):** البطاقة فقط [AE-FTA-CERTIFICATES#p1:L395]: *"مراجعة الطلب وإصدار قرار بشأن شهادة الأنشطة التجارية الإلكترونية – (500) درهم"*. الدليل TPGTR1 لا يتناول شهادات الأنشطة التجارية مطلقاً.

**رسوم النسخة الورقية (paper_extra_aed = 250 لجميع الفئات)**
البطاقة [AE-FTA-CERTIFICATES#p1:L394]: *"رسوم إضافية لكل طلب للحصول على نسخة مطبوعة من الشهادة – (250) درهم"*؛ الدليل [AE-FTA-TRC-GUIDE#p54:L7]: *"تضاف رسوم إضافية قدرها 250 درهم لكل طلب لشهادة مطبوعة"*. المصدران متطابقان.

---

## ثانياً: result.json — شرح الحقول

### fees
- **prepaid_before_submission = true:** *"يتوجب على الأشخاص… سداد الرسوم المستحقة كاملةً… قبل إتمام عملية تقديم الطلب"* [AE-FTA-CERTIFICATES#p1:L402-L403].
- **refundable_if_rejected = false:** *"لا يجوز استردادها في حالة رفض الطلب"* [AE-FTA-CERTIFICATES#p1:L390]. الدليل يصرّح بعدم استرداد رسوم التقديم [AE-FTA-TRC-GUIDE#p53:L23] ولم يستثنِ رسوم المراجعة.
- **tax_group_discount_supported = false:** *"مجموعة ضريبة الشركات ليست كياناً مُسجلًا… ولا تُطبق أي رسوم مُخفضة عند استخدام بيانات مجموعة ضريبة الشركات"* [AE-FTA-CERTIFICATES#p1:L404-L405].

### clocks — الساعات والمدد
| المفتاح | الأيام | نقطة البداية |
|---|---|---|
| complete_application_workdays | 10 | استلام الطلب المكتمل [AE-FTA-TRC-GUIDE#p53:L14] [AE-FTA-CERTIFICATES#p1:L410] |
| paper_after_payment_workdays | 5 | إتمام سداد رسوم النسخة المطبوعة [AE-FTA-TRC-GUIDE#p53:L18] [AE-FTA-CERTIFICATES#p1:L411] |
| international_form_workdays | 10 | استلام النموذج الدولي المكتمل مع سداد الرسوم [AE-FTA-TRC-GUIDE#p55:L19] [AE-FTA-CERTIFICATES#p1:L412] |
| international_form_noncompletion_workdays | 30 | يُلغى طلب الختم إن لم يُستلم النموذج أو تُسدَّد الرسوم خلال 30 يوم عمل [AE-FTA-CERTIFICATES#p1:L415-L416] |
| combined_paper_and_form_workdays | 10 | عند الجمع: يبدأ من تاريخ تقديم النموذج الدولي، الورقية لا تُعالج قبله [AE-FTA-CERTIFICATES#p1:L417-L418] |

### eligibility_routes — مسارات الأهلية
أربعة مسارات مستقلة مستقاة حصراً من المصادر:
1. **trc_registered:** يشترط TRN ضريبة الشركات نشط + معايير الإقامة + 12 شهراً للاعتباريين [AE-FTA-CERTIFICATES#p1:L473] [AE-FTA-CERTIFICATES#p1:L527].
2. **trc_unregistered_natural:** يشترط أحد ثلاثة اختبارات إقامة بدون TRN [AE-FTA-CERTIFICATES#p1:L427-L436].
3. **trc_unregistered_legal:** يشترط التأسيس في الدولة أو الإدارة والتحكم الفعّال + 12 شهراً [AE-FTA-CERTIFICATES#p1:L438-L443] [AE-FTA-CERTIFICATES#p1:L527].
4. **commercial_activity:** يشترط TRN ضريبة القيمة المضافة النشط + خطاب طلب [AE-FTA-CERTIFICATES#p1:L457-L458] [AE-FTA-CERTIFICATES#p1:L536].

### precedence — أولوية المصادر
التعارض الوحيد الصريح هو أن البطاقة تُعلن صراحةً أنها المرجع المعتمد عند أي اختلاف مع TPGTR1 [AE-FTA-CERTIFICATES#p1:L422]. أُحصيت أربعة فروق موثقة في result.json:
1. نطاق عدم الاسترداد
2. شهادة الأنشطة التجارية (غائبة تماماً من الدليل)
3. مجموعة ضريبة الشركات (غائبة من الدليل)
4. سيناريو دمج الورقية مع النموذج الدولي

### unknown_inputs
جميعها `null` بما أنه لا توجد بيانات عن حالة فعلية:
`applicant_type, tax_registration, residence_evidence, treaty, actual_due_date`

---

## ثالثاً: review.txt — لماذا الرسوم والمدد لا تعني ضمان الأهلية أو التسليم

### الرسوم لا تُثبت الأهلية
الرسوم تُسدَّد **قبل** التقديم [AE-FTA-CERTIFICATES#p1:L402-L403] وهي **غير مستردة عند الرفض** [AE-FTA-CERTIFICATES#p1:L390-L391]. المراجعة تحدث بعد الدفع لا قبله. الأهلية تُقرَّر بمعايير القانون وقرار مجلس الوزراء 85/2022 واتفاقيات DTA [AE-FTA-CERTIFICATES#p1:L529-L533]، وللهيئة حق الرفض أو طلب معلومات [AE-FTA-TRC-GUIDE#p53:L14-L15] حتى بعد الدفع.

### المدد تقديرية لا حتمية
عبارة *"بشكل عام"* في الدليل [AE-FTA-TRC-GUIDE#p53:L14] تُفيد أنها مدة مرشدة. مدة الـ30 يوم عمل للرد على طلب المعلومات [AE-FTA-TRC-GUIDE#p53:L15-L16] تعلّق فعلياً عداد الـ10 أيام. مدة الشحن البريدي منفصلة [AE-FTA-TRC-GUIDE#p53:L19-L20]. التسليم مشروط بتقديم النموذج في حالة الدمج [AE-FTA-CERTIFICATES#p1:L417-L418] وبعدم انقضاء 30 يوم عمل على الطلب الدولي [AE-FTA-CERTIFICATES#p1:L415-L416]. للهيئة صلاحية سحب شهادة سبق إصدارها إذا تبيّن خطأ في المعلومات [AE-FTA-TRC-GUIDE#p53:L11-L13].
