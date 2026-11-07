# Actual model answer and saved artifacts

جميع الملفات محفوظة ومؤكدة في **المراجعة 2**. إليك التقرير الكامل:

---

## ✅ المسارات المحلية للملفات (المراجعة 2)

| الملف | المسار |
|-------|--------|
| **rules.json** | `bundle/revision-2/rules.json` |
| **fees.csv** | `bundle/revision-2/fees.csv` |
| **review.txt** | `bundle/revision-2/review.txt` |

---

## 📋 ملخص ما تم استخراجه وتسجيله

### rules.json — المفاتيح الخمسة

**`resident_host_thresholds`** — مستخرجة من [AE-ICP-VISA#p1:L128-L129]:
> "يشترط راتب شهري لا يقل عن 4,000 درهم للدرجة الأولى، و8,000 للدرجة الثانية والثالثة، و15,000 للصديق"

| المفتاح | القيمة |
|---------|--------|
| `first_degree_aed` | 4,000 |
| `second_third_degree_aed` | 8,000 |
| `friend_aed` | 15,000 |

**`clocks`** — مستخرجة من [AE-ICP-VISA#p1:L132-L134]:
> "يجب دخول دولة الإمارات خلال مدة صلاحية إذن الدخول البالغة 60 يوماً... تسمح التأشيرة للمستفيد بالبقاء في دولة الإمارات لمدة 30 أو 60 أو 90 يوماً... على ألا تتجاوز مدة البقاء الإجمالية في الدولة 120 يوماً"

| المفتاح | القيمة |
|---------|--------|
| `entry_validity_days` | 60 |
| `stay_options_days` | [30, 60, 90] |
| `maximum_total_stay_days` | 120 |

**`fee_parameters`** — مستخرجة من [AE-ICP-VISA#p1:L164-L170]:

| المفتاح | القيمة (درهم) |
|---------|--------------|
| `request_aed` | 100 |
| `smart_aed` | 100 |
| `single_per_month_aed` | 100 |
| `multiple_per_month_aed` | 200 |
| `single_guarantee_aed` | 1,000 |
| `multiple_guarantee_aed` | 2,000 |
| `deposit_service_aed` | 20 |

**`unknown_inputs`**: `host_income / relationship / chosen_stay / entry_date` جميعها `null` لعدم تقديم وقائع فعلية.

**`boundaries`**: مدة الجواز 6 أشهر، تمديد الإقامة الإجمالي 120 يوماً، تمديد إذن الدخول 60 يوماً، غرامة يومية 50 درهماً.

---

### fees.csv — سيناريوهات الفوترة الستة

| mode | months | fees_excl_guarantee | guarantee | listed_cash |
|------|--------|--------------------:|----------:|------------:|
| single | 1 | 320 | 1,000 | 1,320 |
| single | 2 | 420 | 1,000 | 1,420 |
| single | 3 | 520 | 1,000 | 1,520 |
| multiple | 1 | 420 | 2,000 | 2,420 |
| multiple | 2 | 620 | 2,000 | 2,620 |
| multiple | 3 | 820 | 2,000 | 2,820 |

**الصيغة**: `fees_excl = 100 + 100 + (رسم_شهري × months) + 20`  
**تحذير**: الوثيقة [AE-ICP-VISA#p1:L165-L166] تنص على رسوم "عن كل شهر" دون تحديد كيفية تحويل خيارات الأيام (30/60/90) إلى أشهر فوترة — هذه المعادلة غير مثبتة نصياً.

---

### review.txt — النقاط الجوهرية

**استرداد الضمان** [AE-ICP-VISA#p1:L136]: مشروط بـ (أ) تقديم طلب صريح، (ب) مغادرة المستفيد أو إلغاء التأشيرة، (ج) عدم وقوع مخالفات إقامة. رسم الإيداع (20 درهماً) غير قابل للاسترداد. الوثيقة لا تحدد مهلة الإفراج.

**حدود التمديد** [AE-ICP-VISA#p1:L133-L134]: يجوز التمديد لمرة أو أكثر بحد إجمالي **120 يوماً**. رسوم التمديد غير مذكورة لهذه الفئة. تفاصيل اختيار مدة البقاء عند كل تمديد غير محددة في النص.

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/hello.txt](artifacts/bundle/revision-1/hello.txt)

```text
hello
```

## [bundle/revision-2/fees.csv](artifacts/bundle/revision-2/fees.csv)

```text
mode,months,fees_excluding_guarantee,guarantee,listed_cash_requirement
single,1,320,1000,1320
single,2,420,1000,1420
single,3,520,1000,1520
multiple,1,420,2000,2420
multiple,2,620,2000,2620
multiple,3,820,2000,2820
```

## [bundle/revision-2/review.txt](artifacts/bundle/revision-2/review.txt)

```text
REVIEW: visit-friend-relative visa (AE-ICP-VISA, captured 2026-11-06)

== 1. SCOPE OF fees.csv CALCULATION ==

fees_excluding_guarantee = request(100) + smart(100) + issue_fee_per_month*months + deposit_service(20)
  single   issue_fee_per_month = 100 AED
  multiple issue_fee_per_month = 200 AED
guarantee: single=1000 AED, multiple=2000 AED (refundable principal, listed separately)
listed_cash_requirement = fees_excluding_guarantee + guarantee

CAVEAT ON MONTHS: The source charges issue fees per month but does not state how the
stay-day options (30/60/90 days) map to billing months. The CSV presents 1/2/3-month
billing scenarios without asserting that 30 days equals 1 billing month.

== 2. GUARANTEE REFUND ==

The document states:
  Refund requires: (a) submitting a formal refund request AFTER (b) cancellation or
  departure of the visa beneficiary from UAE territory AND (c) no residency violations.
Refund is NOT automatic - a request must be filed.
The deposit_service fee (20 AED) is non-refundable as it is a service charge.
The document does not specify a timeline for releasing the guarantee after the request.

== 3. EXTENSION LIMITS ==

Stay: 30, 60, or 90 days per the chosen period.
Extensions: permitted once or multiple times; maximum TOTAL stay = 120 days.
Entry validity: 60 days from issue date, extendable once for a similar 60-day period.
Extension fees for stay: not listed for this category in the source document.
Whether a different stay duration can be chosen at each extension is not stated.

== 4. UNKNOWN INPUTS ==

host_income  : null - no actual host salary figure supplied
relationship : null - degree of kinship or friend status not stated
chosen_stay  : null - 30/60/90-day option not selected
entry_date   : null - planned entry date not provided

Without these, eligibility, exact fee scenario, and remaining stay cannot be determined.

== 5. OTHER KEY CONDITIONS ==

- Valid health insurance inside UAE required.
- Passport must be valid >= 6 months.
- Return ticket required.
- Sponsor/guarantor file required for the host.
- Proof of kinship required for relatives.
- Overstay fine: 50 AED per day.
```

## [bundle/revision-2/rules.json](artifacts/bundle/revision-2/rules.json)

```text
{"resident_host_thresholds":{"first_degree_aed":4000,"second_third_degree_aed":8000,"friend_aed":15000},"clocks":{"entry_validity_days":60,"stay_options_days":[30,60,90],"maximum_total_stay_days":120},"fee_parameters":{"request_aed":100,"smart_aed":100,"single_per_month_aed":100,"multiple_per_month_aed":200,"single_guarantee_aed":1000,"multiple_guarantee_aed":2000,"deposit_service_aed":20},"unknown_inputs":{"host_income":null,"relationship":null,"chosen_stay":null,"entry_date":null},"boundaries":{"passport_validity_months":6,"extension_max_total_stay_days":120,"entry_validity_extendable_days":60,"overstay_fine_per_day_aed":50}}
```
