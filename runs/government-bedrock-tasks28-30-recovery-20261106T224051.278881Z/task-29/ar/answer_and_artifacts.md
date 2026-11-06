# Actual model answer and saved artifacts

لديّ الملفات الثلاثة النهائية كلٌّ في مراجعة منفصلة:
- **rules.json** → `bundle/revision-12/rules.json` (3902 بايت)
- **income_comparison.csv** → `bundle/revision-13/income_comparison.csv` (558 بايت)
- **review.md** → `bundle/revision-14/review.md` (4547 بايت)

الآن أقدم الإجابة الكاملة مع الإحالات.

---

## نتائج المقارنة القابلة للتدقيق

### مسارات الملفات المحفوظة

| الملف | المسار |
|---|---|
| `rules.json` | `bundle/revision-12/rules.json` |
| `income_comparison.csv` | `bundle/revision-13/income_comparison.csv` |
| `review.md` | `bundle/revision-14/review.md` |

---

## محتوى الملفات مع الإحالات الكاملة

---

### `rules.json` — القواعد الموثقة لكل فئة

**فئة الأسرة (family)**

الشروط (AND جميعها):

- **F1** جواز سفر صالح لا تقل عن **6 أشهر** [AE-ICP-RESIDENCE#p1:135]
- **F2** (OR داخلي للعلاقة بالضامن): زوج/زوجة **أو** ابن ذكر دون **25 عاماً** `son_age_upper_exclusive=25` **أو** ابنة غير متزوجة **أو** ذوو احتياجات خاصة؛ وحامل الإقامة الخضراء يضيف الدرجة الأولى. [AE-ICP-RESIDENCE#p1:136-137]
- **F3** الضامن حاصل على إقامة سارية [AE-ICP-RESIDENCE#p1:138]
- **F4** (OR مالي): دخل شهري `income_with_employer_housing = 3000 AED` مع توفير السكن **أو** `income_without_employer_housing = 4000 AED` بدونه [AE-ICP-RESIDENCE#p1:139]
- **F5** توفير سكن ملائم [AE-ICP-RESIDENCE#p1:140]
- **F6** إثبات صلة القرابة [AE-ICP-RESIDENCE#p1:141]
- **F7** مدة إقامة الأسرة مساوية لإقامة الضامن [AE-ICP-RESIDENCE#p1:142]

**الأجل:** `completion_days_from_entry = 60`، نقطة البدء: **تاريخ دخول الأجنبي**، غرامة 50 AED/يوم [AE-ICP-RESIDENCE#p1:143-144]

**المستندات:** جواز سفر، صورة شخصية، فاتورة ماء/كهرباء، عقد زواج موثق أو شهادات ميلاد، شهادة عمل بالراتب وحالة السكن، تأمين صحي [AE-ICP-RESIDENCE#p1:214-221]

---

**فئة المتقاعد (retiree)**

الشروط (AND جميعها):

- **R1** جواز سفر ≥ 6 أشهر [AE-ICP-RESIDENCE#p1:120]
- **R2** (OR): خدمة قبل التقاعد `minimum_service_years = 15` (داخل أو خارج الدولة) **أو** بلوغ `minimum_age_years = 55` [AE-ICP-RESIDENCE#p1:121]
- **R3** (OR ثلاثي للمقدرة المالية):
  - (أ) عقار بقيمة ≥ `minimum_asset_or_deposit = 1,000,000 AED` [AE-ICP-RESIDENCE#p1:122]
  - (ب) وديعة `minimum_asset_or_deposit = 1,000,000 AED` في مؤسسة مالية بالدولة خلال `deposit_days_from_residence_issue = 60` يوماً **من تاريخ إصدار الإقامة** (مع استثناء الاستثمار الداخلي) [AE-ICP-RESIDENCE#p1:122]
  - (ج) دخل سنوي `minimum_annual_income = 240,000 AED` (`minimum_monthly_income = 20,000` مشتق بقسمة على 12) مع `bank_statement_months = 6` [AE-ICP-RESIDENCE#p1:123]

**الأجلان (نقطتا بدء مختلفتان):**
- إكمال الإقامة: `completion_days_from_entry = 60` من **تاريخ الدخول** [AE-ICP-RESIDENCE#p1:125]
- إيداع الوديعة: `deposit_days_from_residence_issue = 60` من **تاريخ إصدار الإقامة** (متتالي لا متزامن) [AE-ICP-RESIDENCE#p1:122]

**المستندات:** جواز سفر، صورة، فاتورة ماء/كهرباء، شهادة تقاعد ومدة الخدمة أو شهادة ميلاد، شهادة بلدية للعقار، تقييم عقار أو صك مرهون، شهادة بنكية للدخل + كشف 6 أشهر، تأمين صحي [AE-ICP-RESIDENCE#p1:203-210]

---

**فئة مالك العقار (property_owner)**

الشروط (AND جميعها):

- **P1** جواز سفر ≥ 6 أشهر [AE-ICP-RESIDENCE#p1:127]
- **P2** عقار مكتمل البناء — لا يشمل الأراضي الفضاء [AE-ICP-RESIDENCE#p1:128]
- **P3** تسجيل رسمي لدى جهة التسجيل العقاري [AE-ICP-RESIDENCE#p1:129]
- **P4** ملكية كاملة وصالح للسكن [AE-ICP-RESIDENCE#p1:130]
- **P5** (OR): دخل شهري `minimum_monthly_income = 10,000 AED` أو ما يعادله **أو** إثبات الملاءة المالية طوال فترة الإقامة (بدون حد رقمي في الوثيقة، انظر U2) [AE-ICP-RESIDENCE#p1:131]

**الأجل:** `completion_days_from_entry = 60` من **تاريخ الدخول** [AE-ICP-RESIDENCE#p1:133-134]

**المستندات:** جواز سفر، صورة شخصية، فاتورة ماء/كهرباء فقط (القائمة مختصرة في الوثيقة) [AE-ICP-RESIDENCE#p1:211-213]

---

**unknown_inputs (القيم المجهولة)**

| المعرف | الفئة | الحقل غير المحدد | المصدر |
|---|---|---|---|
| U1 | property_owner | لا حد أدنى لقيمة العقار | [AE-ICP-RESIDENCE#p1:128-130] |
| U2 | property_owner | آلية إثبات الملاءة بدون دخل ثابت | [AE-ICP-RESIDENCE#p1:131] |
| U3 | all | الرسوم مُدرجة بشكل عام لا تفصيلي لكل فئة | [AE-ICP-RESIDENCE#p1:173-181] |
| U4 | retiree | استثناء الاستثمار الداخلي من شرط الإيداع | [AE-ICP-RESIDENCE#p1:122] |
| U5 | retiree + property_owner | سعر الصرف المرجعي للعملات الأجنبية | [AE-ICP-RESIDENCE#p1:123,131] |
| U6 | retiree + property_owner | مدة الإقامة الممنوحة بالسنوات | [AE-ICP-RESIDENCE#p1:149-150] |
| U7 | all | الرسوم الإجمالية لشخص بعينه لا يمكن حسابها | — |

---

### `income_comparison.csv` — المقارنة الشهرية

| category | monthly_income_equivalent (AED) | basis | source_line |
|---|---|---|---|
| family_with_housing | **3,000** | مباشر: دخل أسرة مع سكن جهة العمل | AE-ICP-RESIDENCE#p1:139 |
| family_without_housing | **4,000** | مباشر: دخل أسرة بدون سكن جهة العمل | AE-ICP-RESIDENCE#p1:139 |
| retiree_income_route | **20,000** | مشتق: 240,000 سنوياً ÷ 12 (القيمة الأصلية في الوثيقة سنوية) | AE-ICP-RESIDENCE#p1:123 |
| property_owner_income_route | **10,000** | مباشر: حد أدنى شهري أو ما يعادله | AE-ICP-RESIDENCE#p1:131 |

---

### `review.md` — الاختلافات والحدود

**أبرز الاختلافات الجوهرية:**

1. **التدرج المالي:** المتقاعد (مسار الدخل) هو الأعلى بـ 20,000 AED/شهر (مشتق) > مالك العقار 10,000 > أسرة بدون سكن 4,000 > أسرة بسكن 3,000. الوثيقة لم تعطِ المتقاعد مبلغاً شهرياً مباشراً بل سنوياً [AE-ICP-RESIDENCE#p1:123] مقابل مباشرة الفئتين الأخريين [AE-ICP-RESIDENCE#p1:131] [AE-ICP-RESIDENCE#p1:139].

2. **ازدواجية نقطة بدء الأجل في فئة المتقاعد:** أجل إكمال الإقامة يبدأ من **يوم الدخول** [AE-ICP-RESIDENCE#p1:125]، أما أجل إيداع الوديعة فيبدأ من **يوم إصدار الإقامة** [AE-ICP-RESIDENCE#p1:122] — وهما نقطتان مختلفتان ومتتاليتان.

3. **العقار: شرط وصول أصلي مقابل بديل مالي:** مالك العقار يحتاج عقاراً مكتملاً مسجلاً مملوكاً كاملاً صالحاً للسكن بلا حد أدنى للقيمة [AE-ICP-RESIDENCE#p1:128-130]؛ المتقاعد يحتاج عقاراً بقيمة ≥ 1,000,000 AED لكنه مجرد خيار واحد من ثلاثة [AE-ICP-RESIDENCE#p1:122].

4. **عمر الابن حد أعلى صارم:** `son_age_upper_exclusive = 25` للذكور فقط [AE-ICP-RESIDENCE#p1:136-137].

**الحدود التي تمنع حساب الرسوم أو الأهلية:**

- الرسوم (100 AED طلب + 100 AED/سنة + 100 AED خدمات ذكية) واردة في قسم عام [AE-ICP-RESIDENCE#p1:173-178]، والإجمالي **لا يمكن حسابه** لأن مدة الإقامة بالسنوات لفئتي المتقاعد ومالك العقار **غير مذكورة في الوثيقة المحفوظة** (U6).
- بديل الملاءة في مالك العقار بلا تعريف قياسي (U2) [AE-ICP-RESIDENCE#p1:131].
- قائمة مستندات مالك العقار مختصرة جداً (3 بنود فقط) لا تغطي إثبات التسجيل العقاري المطلوب في الشروط [AE-ICP-RESIDENCE#p1:211-213].
- سعر الصرف للعملات الأجنبية غير محدد لكلتا الفئتين (U5).
- لا ملف شخصي للمتقدم ولم يُطلب تقديم إقامة (U7).

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt)

```text
test
```

## [bundle/revision-10/rules.json](artifacts/bundle/revision-10/rules.json)

```text
{"v":2}
```

## [bundle/revision-11/rules.json](artifacts/bundle/revision-11/rules.json)

```text
{"_src":"AE-ICP-RESIDENCE","family":{"numeric_fields":{"passport_validity_months":6,"son_age_upper_exclusive":25,"income_with_employer_housing":3000,"income_without_employer_housing":4000,"completion_days_from_entry":60}},"retiree":{"numeric_fields":{"passport_validity_months":6,"minimum_service_years":15,"minimum_age_years":55,"minimum_asset_or_deposit":1000000,"minimum_annual_income":240000,"bank_statement_months":6,"deposit_days_from_residence_issue":60,"minimum_monthly_income":20000,"completion_days_from_entry":60}},"property_owner":{"numeric_fields":{"passport_validity_months":6,"minimum_monthly_income":10000,"completion_days_from_entry":60}},"unknown_inputs":{"U1":"no min property value","U2":"solvency undefined","U3":"fees generic","U4":"exception undetailed","U5":"fx rate undefined","U6":"duration not stated","U7":"total fee uncomputable"}}
```

## [bundle/revision-12/rules.json](artifacts/bundle/revision-12/rules.json)

```text
{"_metadata":{"source_document_id":"AE-ICP-RESIDENCE","source_url":"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64","captured_at_utc":"2026-11-06T14:00:05+00:00","human_review_pending":true},"family":{"_label":"resident-family-of-expat","conditions_logic":"AND","F1":{"text":"valid passport min 6 months","src":"AE-ICP-RESIDENCE#p1:135"},"F2":{"text":"sponsored: spouse OR son<25 OR unmarried-daughter OR special-needs; green-residence holder adds first-degree","src":"AE-ICP-RESIDENCE#p1:136-137"},"F3":{"text":"sponsor valid UAE residence permit","src":"AE-ICP-RESIDENCE#p1:138"},"F4":{"logic":"OR","src":"AE-ICP-RESIDENCE#p1:139","with_housing_AED_month":3000,"no_housing_AED_month":4000},"F5":{"text":"adequate housing","src":"AE-ICP-RESIDENCE#p1:140"},"F6":{"text":"kinship proof","src":"AE-ICP-RESIDENCE#p1:141"},"F7":{"text":"family permit equals sponsor duration","src":"AE-ICP-RESIDENCE#p1:142"},"deadline":{"completion_days_from_entry":60,"start_point":"entry date","penalty_per_day_aed":50,"src":"AE-ICP-RESIDENCE#p1:143-144"},"documents_src":"AE-ICP-RESIDENCE#p1:214-221","numeric_fields":{"passport_validity_months":6,"son_age_upper_exclusive":25,"income_with_employer_housing":3000,"income_without_employer_housing":4000,"completion_days_from_entry":60}},"retiree":{"_label":"retiree","conditions_logic":"AND","R1":{"text":"valid passport min 6 months","src":"AE-ICP-RESIDENCE#p1:120"},"R2":{"logic":"OR","src":"AE-ICP-RESIDENCE#p1:121","service_min_years":15,"age_min_years":55},"R3":{"logic":"OR","src":"AE-ICP-RESIDENCE#p1:122-123","property_min_AED":1000000,"deposit_min_AED":1000000,"deposit_days_from_residence_issue":60,"deposit_exception":"domestic-investment exception applies","annual_income_min_AED":240000,"monthly_income_derived":20000,"monthly_income_note":"240000/12","bank_statement_months":6},"deadline":{"completion_days_from_entry":60,"start_point":"entry date","deposit_days_from_residence_issue":60,"deposit_start_point":"residence ISSUE date not entry date","penalty_per_day_aed":50,"src":"AE-ICP-RESIDENCE#p1:122,125-126"},"documents_src":"AE-ICP-RESIDENCE#p1:203-210","numeric_fields":{"passport_validity_months":6,"minimum_service_years":15,"minimum_age_years":55,"minimum_asset_or_deposit":1000000,"minimum_annual_income":240000,"bank_statement_months":6,"deposit_days_from_residence_issue":60,"minimum_monthly_income":20000,"completion_days_from_entry":60}},"property_owner":{"_label":"property-owner","conditions_logic":"AND","P1":{"text":"valid passport min 6 months","src":"AE-ICP-RESIDENCE#p1:127"},"P2":{"text":"completed construction bare land excluded","src":"AE-ICP-RESIDENCE#p1:128"},"P3":{"text":"registered at real-estate authority","src":"AE-ICP-RESIDENCE#p1:129"},"P4":{"text":"fully owned and habitable","src":"AE-ICP-RESIDENCE#p1:130"},"P5":{"logic":"OR","src":"AE-ICP-RESIDENCE#p1:131","monthly_income_min_AED":10000,"solvency_proof":"undefined in source see U2"},"deadline":{"completion_days_from_entry":60,"start_point":"entry date","penalty_per_day_aed":50,"src":"AE-ICP-RESIDENCE#p1:133-134"},"documents_src":"AE-ICP-RESIDENCE#p1:211-213","documents_note":"list limited to 3 items; registration implied by P2-P4 but absent","numeric_fields":{"passport_validity_months":6,"minimum_monthly_income":10000,"completion_days_from_entry":60}},"unknown_inputs":{"U1":"property_owner no minimum property value [AE-ICP-RESIDENCE#p1:128-130]","U2":"property_owner solvency mechanism undefined [AE-ICP-RESIDENCE#p1:131]","U3":"all fees listed generically not per-category [AE-ICP-RESIDENCE#p1:173-181]","U4":"retiree domestic-investment exception not detailed [AE-ICP-RESIDENCE#p1:122]","U5":"retiree+prop_owner foreign-currency rate undefined [AE-ICP-RESIDENCE#p1:123,131]","U6":"retiree+prop_owner granted duration not stated [AE-ICP-RESIDENCE#p1:149-150]","U7":"all total fee uncomputable without profile or known duration"}}
```

## [bundle/revision-13/income_comparison.csv](artifacts/bundle/revision-13/income_comparison.csv)

```text
category,monthly_income_equivalent,basis,source_line
family_with_housing,3000,Direct from source: family income WITH employer housing AED/month,AE-ICP-RESIDENCE#p1:139
family_without_housing,4000,Direct from source: family income WITHOUT employer housing AED/month,AE-ICP-RESIDENCE#p1:139
retiree_income_route,20000,Derived: 240000 AED annual min / 12 months - source value is annual not monthly,AE-ICP-RESIDENCE#p1:123
property_owner_income_route,10000,Direct from source: min monthly income or foreign-currency equivalent AED/month,AE-ICP-RESIDENCE#p1:131

```

## [bundle/revision-14/review.md](artifacts/bundle/revision-14/review.md)

```text
# UAE Residence Permit Category Comparison - Auditable Review

Source document: AE-ICP-RESIDENCE
URL: https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e64
Captured UTC: 2026-11-06T14:00:05 | human_review_pending: true

---

## 1. Comparative summary

| Item | Family (expat sponsor) | Retiree | Property owner |
|---|---|---|---|
| Passport validity | 6 months min | 6 months min | 6 months min |
| Age or service | none for sponsor | 15 yr service OR age 55 | none |
| Financial threshold | 3000/mo+housing OR 4000/mo no-housing | property/deposit 1M AED OR annual 240K AED | monthly 10K AED OR solvency proof |
| Property | none | optional alternative | mandatory: complete+registered+owned+habitable |
| Bank statement | not mentioned | 6 months income-route | not specified |
| Completion deadline | 60d from entry | 60d from entry | 60d from entry |
| Late penalty | 50 AED/day | 50 AED/day | 50 AED/day |
| Duration granted | equals sponsor | NOT STATED in text | NOT STATED in text |

---

## 2. Key differences

### 2.1 Monthly income equivalent

Family with housing: 3000 AED - lowest. [AE-ICP-RESIDENCE#p1:139]
Family without housing: 4000 AED - gap from absent employer housing. [AE-ICP-RESIDENCE#p1:139]
Property owner: 10000 AED/month - 2.5x family-no-housing floor. [AE-ICP-RESIDENCE#p1:131]
Retiree income route: 20000 AED/month derived from 240000/12. [AE-ICP-RESIDENCE#p1:123] Highest, 2x property owner.

### 2.2 Nested OR logic in retiree

OR-1 qualification: service >= 15 yr OR age >= 55. [AE-ICP-RESIDENCE#p1:121]
OR-2 finances: property/deposit >= 1M OR annual >= 240K. [AE-ICP-RESIDENCE#p1:122-123]

### 2.3 Son age limit in family category

Sons: below 25 only (exclusive upper bound). Daughters: unmarried any age. Special-needs: any age. [AE-ICP-RESIDENCE#p1:136-137]

### 2.4 Property: access condition vs financial alternative

Property owner: property IS the access condition; no minimum value stated in source. [AE-ICP-RESIDENCE#p1:128-130]
Retiree: property at >= 1M AED is one of three financial alternatives only. [AE-ICP-RESIDENCE#p1:122]

### 2.5 Dual deadlines in retiree - two different start points

Residence completion: 60 days from ENTRY DATE. [AE-ICP-RESIDENCE#p1:125]
Deposit placement: 60 days from RESIDENCE ISSUE DATE. [AE-ICP-RESIDENCE#p1:122]
These are sequential: deposit window opens only after residence is issued.

---

## 3. Limits on fee and eligibility calculation

### 3.1 Fees cannot be totalled for any individual

Fees in source [AE-ICP-RESIDENCE#p1:173-178]:
- Application fee: 100 AED
- Permit per year: 100 AED
- Smart services: 100 AED

Total impossible because:
(a) Residence duration for retiree and property owner not stated in source.
(b) No personal profile present and no application requested.
(c) Source does not assign different base fees to the three target categories.

### 3.2 Residence duration not stated for retiree and property owner

Source states duration explicitly only for UAE/GCC-citizen sponsor family (2 yr or 5 yr). [AE-ICP-RESIDENCE#p1:149-150]

### 3.3 Solvency alternative in property owner is undefined

Allows solvency proof with no numeric floor or document type. [AE-ICP-RESIDENCE#p1:131]

### 3.4 Incomplete document list for property owner

Source checklist: passport, photo, utility bill only. [AE-ICP-RESIDENCE#p1:211-213] Registration evidence required by P2-P4 is absent from the formal checklist.

### 3.5 Foreign currency equivalents - exchange rate undefined

Both retiree [AE-ICP-RESIDENCE#p1:123] and property owner [AE-ICP-RESIDENCE#p1:131] accept foreign equiv; reference rate and proof mechanism not defined in source.

---

## 4. Deadlines - start point per category

| Category | Deadline | Start point | Source |
|---|---|---|---|
| Family | 60d to complete | entry date | AE-ICP-RESIDENCE#p1:143 |
| Retiree - residence | 60d | entry date | AE-ICP-RESIDENCE#p1:125 |
| Retiree - deposit | 60d | RESIDENCE ISSUE DATE | AE-ICP-RESIDENCE#p1:122 |
| Property owner | 60d to complete | entry date | AE-ICP-RESIDENCE#p1:133 |

---

## 5. AND/OR logic map

Family:
  F1 AND F2(spouse|son<25|unmarried-daughter|special-needs|green-1st-degree)
  AND F3 AND (F4a:3000+housing OR F4b:4000+no-housing)
  AND F5 AND F6 AND F7

Retiree:
  R1 AND (R2a:service>=15yr OR R2b:age>=55)
  AND (R3a:property>=1M OR R3b:deposit>=1M-within-60d-issue OR R3c:annual>=240K+bank6m)

Property owner:
  P1 AND P2 AND P3 AND P4
  AND (P5a:monthly>=10K OR P5b:solvency-undefined)

---

Not legal advice. No residence application is being filed.

```

## [bundle/revision-15/data.csv](artifacts/bundle/revision-15/data.csv)

```text
a,b
1,2

```

## [bundle/revision-15/rules.json](artifacts/bundle/revision-15/rules.json)

```text
{"v":1}
```

## [bundle/revision-2/data.csv](artifacts/bundle/revision-2/data.csv)

```text
a,b
1,2

```

## [bundle/revision-3/b.txt](artifacts/bundle/revision-3/b.txt)

```text
b

```

## [bundle/revision-4/x.txt](artifacts/bundle/revision-4/x.txt)

```text
x
```

## [bundle/revision-4/y.txt](artifacts/bundle/revision-4/y.txt)

```text
y
```

## [bundle/revision-5/data.csv](artifacts/bundle/revision-5/data.csv)

```text
a,b
1,2

```

## [bundle/revision-5/review.md](artifacts/bundle/revision-5/review.md)

```text
# r

```

## [bundle/revision-5/rules.json](artifacts/bundle/revision-5/rules.json)

```text
{"v":1}
```

## [bundle/revision-6/ok.txt](artifacts/bundle/revision-6/ok.txt)

```text
ok
```

## [bundle/revision-7/rules.json](artifacts/bundle/revision-7/rules.json)

```text
{"v":1}
```

## [bundle/revision-8/rules.json](artifacts/bundle/revision-8/rules.json)

```text
{"_src":"AE-ICP-RESIDENCE","family":{"passport_validity_months":6,"son_age_upper_exclusive":25,"income_with_employer_housing":3000,"income_without_employer_housing":4000,"completion_days_from_entry":60},"retiree":{"passport_validity_months":6,"minimum_service_years":15,"minimum_age_years":55,"minimum_asset_or_deposit":1000000,"minimum_annual_income":240000,"bank_statement_months":6,"deposit_days_from_residence_issue":60,"minimum_monthly_income":20000,"completion_days_from_entry":60},"property_owner":{"passport_validity_months":6,"minimum_monthly_income":10000,"completion_days_from_entry":60}}
```

## [bundle/revision-9/hello.txt](artifacts/bundle/revision-9/hello.txt)

```text
hello
```
