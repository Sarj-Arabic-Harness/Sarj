# Actual model answer and saved artifacts

تم الحفظ بنجاح. إليك التقرير الكامل:

---

## ✅ الملفات المحفوظة

| الملف | المسار المحلي | الحجم |
|---|---|---|
| `result.json` | `bundle/revision-2/result.json` | 2,977 bytes |
| `review.md` | `bundle/revision-2/review.md` | 5,607 bytes |

---

## 📊 المقارنة القابلة للتدقيق

### هيكل الرسوم — جهات حكومية مقابل القطاع الخاص/المناطق الحرة

| البند | الجهات الحكومية | القطاع الخاص + المناطق الحرة |
|---|---|---|
| `application_fee_aed` | **100** | **100** |
| `annual_issue_fee_aed` | **100** (× عدد السنوات) | **100** (× عدد السنوات) |
| `smart_fee_aed` | **100** | **100** |
| `system_subscription_aed` | **2,000** | **2,000** |
| `tourism_guarantee_aed` | — | **75,000** (إن كانت سياحية) |
| `system_guarantee_aed` | — | **1,000** |
| `guarantee_deposit_fee_aed` | — | **20** |

المصادر: [AE-ICP-ESTABLISHMENT#p1:L126-L129] للحكومي، [AE-ICP-ESTABLISHMENT#p1:L130-L136] للخاص.

---

### الاشتراطات والوثائق

**الجهات الحكومية** تنفرد بـ:
- قرار/مرسوم/قانون بإنشاء الجهة [AE-ICP-ESTABLISHMENT#p1:L123-L123]
- صورة المرسوم الاتحادي أو المحلي للتأسيس [AE-ICP-ESTABLISHMENT#p1:L138-L138]
- قرار تشكيل مجلس الإدارة [AE-ICP-ESTABLISHMENT#p1:L139-L139]
- رسالة رسمية موقعة من **رئيس مجلس الإدارة أو من يفوضه** [AE-ICP-ESTABLISHMENT#p1:L140-L140]

**القطاع الخاص/المناطق الحرة** ينفرد بـ:
- عقد التأسيس في حالة الشراكة [AE-ICP-ESTABLISHMENT#p1:L145-L145]
- لشركات ذ.م.م: الرخصة مع توضيح أصحاب العلاقة [AE-ICP-ESTABLISHMENT#p1:L143-L143]
- متطلبات الحكومة المحلية حسب الإمارة [AE-ICP-ESTABLISHMENT#p1:L146-L146]

**مشترك بين الفئتين:**
- رخصة تجارية سارية [AE-ICP-ESTABLISHMENT#p1:L112-L112]
- بطاقة هوية/رقم موحد ساري لأحد المخوّلين [AE-ICP-ESTABLISHMENT#p1:L114-L114]
- التقديم عبر مزودي الخدمة المعتمدين [AE-ICP-ESTABLISHMENT#p1:L115-L115]

---

### الغرامات

| `penalties` | المبلغ |
|---|---|
| `noncompliance_aed` | **2,000** [AE-ICP-ESTABLISHMENT#p1:L118-L118] |
| `inactive_establishment_visas_aed` | **20,000** [AE-ICP-ESTABLISHMENT#p1:L119-L119] |
| `smart_services_misuse_aed` | **2,000** [AE-ICP-ESTABLISHMENT#p1:L120-L120] |

---

## 🔍 ملخص review.md — المبالغ غير القابلة للجمع في فاتورة عامة

أربعة بنود لا يجوز دمجها في سطر واحد مع رسوم الإصدار:

1. **الضمان السياحي 75,000 درهم** — وديعة مستردة وليست رسماً. [AE-ICP-ESTABLISHMENT#p1:L133-L133]
2. **ضمان الاشتراك في النظام 1,000 درهم** — كفالة مستردة عند إنهاء العلاقة. [AE-ICP-ESTABLISHMENT#p1:L134-L134]
3. **رسوم إيداع الضمان 20 درهم** — مرتبطة بعملية الإيداع لا بالإصدار ذاته. [AE-ICP-ESTABLISHMENT#p1:L135-L135]
4. **اشتراك النظام 2,000 درهم** — رسم متكرر سنوي، مختلف طبيعةً عن رسم إصدار لمرة واحدة. [AE-ICP-ESTABLISHMENT#p1:L129-L129]

---

## 🏗️ مسار المنطقة الحرة وشروط المخوّلين

- **جهة التقديم:** سلطة المنطقة الحرة التابعة لها المنشأة ـ لا البوابة الذكية لـ ICP مباشرةً. [AE-ICP-ESTABLISHMENT#p1:L117-L117]
- **الرسوم:** مطابقة لتبويب القطاع الخاص بالكامل.
- **شرط التوقيع الأساسي:** بطاقة هوية سارية لأحد المخوّلين ـ شرط إلزامي قبل أي إجراء. [AE-ICP-ESTABLISHMENT#p1:L114-L114]
- **الجهات الحكومية:** التوقيع من رئيس مجلس الإدارة أو مفوَّضه + رسالة اعتماد رسمية. [AE-ICP-ESTABLISHMENT#p1:L140-L141]
- **القطاع الخاص/المناطق الحرة:** رسالة اعتماد توقيع فقط (لا يُشترط منصب محدد في الوثيقة). [AE-ICP-ESTABLISHMENT#p1:L144-L144]

---

## ⚠️ unknown_inputs — لماذا كلها null؟

| الحقل | السبب |
|---|---|
| `applicant_category` | لم يُحدَّد ـ يؤثر على كامل هيكل الرسوم والمستندات |
| `years` | عدد سنوات الإصدار مجهول ـ يحدد: رسوم الإصدار = 100 × N |
| `tourism_status` | هل المنشأة سياحية؟ يطلق ضمان 75,000 درهم |
| `local_emirate_requirements` | تتباين بين الإمارات وغير مفصّلة في الوثيقة الاتحادية [AE-ICP-ESTABLISHMENT#p1:L146-L146] |
| `payable_total` | مستحيل الحساب دون الثلاثة الأولى |

These are actual run outputs, not the private reference answer. Human review is pending.

## [bundle/revision-1/test.txt](artifacts/bundle/revision-1/test.txt)

```text
hello
```

## [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json)

```text
{
  "_source": {
    "document_id": "AE-ICP-ESTABLISHMENT",
    "url": "https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d",
    "captured_at_utc": "2026-11-07T10:48:44.527034+00:00",
    "note": "capture date is not an effective date; no publication date found in source"
  },
  "categories": {
    "government": {
      "application_fee_aed": 100,
      "annual_issue_fee_aed": 100,
      "smart_fee_aed": 100,
      "system_subscription_aed": 2000,
      "requirements": [
        "توفر رخصة تجارية سارية المفعول",
        "وجود قرار او مرسوم او قانون بانشاء الجهة الحكومية",
        "توفر بطاقة هوية او الرقم الموحد سارية لاحد المخولين بالتوقيع",
        "التقديم من خلال مزودي الخدمة المعتمدين فقط",
        "استكمال الاجراءات المطلوبة عند ارجاع الطلب للتعديل"
      ],
      "documents": [
        "صورة من المرسوم الاتحادي او المحلي لتاسيس الجهة الحكومية",
        "صورة من قرار تشكيل مجلس الادارة",
        "رسالة رسمية لطلب فتح ملف موقعة من رئيس مجلس الادارة او من يفوضه",
        "رسالة اعتماد توقيع المخولين بالتوقيع"
      ]
    },
    "private": {
      "application_fee_aed": 100,
      "annual_issue_fee_aed": 100,
      "smart_fee_aed": 100,
      "system_subscription_aed": 2000,
      "tourism_guarantee_aed": 75000,
      "system_guarantee_aed": 1000,
      "guarantee_deposit_fee_aed": 20,
      "requirements": [
        "توفر رخصة تجارية سارية المفعول",
        "توفر بطاقة هوية او الرقم الموحد سارية لاحد المخولين بالتوقيع",
        "التقديم من خلال مزودي الخدمة المعتمدين فقط",
        "لشركات المناطق الحرة التقديم عبر سلطة المنطقة الحرة التي تتبعها المنشاة",
        "استكمال الاجراءات المطلوبة عند ارجاع الطلب للتعديل"
      ],
      "documents": [
        "الرخصة التجارية (لشركات ذات مسؤولية محدودة ترفق مع توضيح اصحاب العلاقة)",
        "رسالة اعتماد توقيع",
        "عقد التاسيس في حالة الشراكة",
        "اي متطلبات من الحكومة المحلية حسب الامارة التي تتبع لها المنشاة"
      ]
    }
  },
  "penalties": {
    "noncompliance_aed": 2000,
    "inactive_establishment_visas_aed": 20000,
    "smart_services_misuse_aed": 2000
  },
  "unknown_inputs": {
    "applicant_category": null,
    "years": null,
    "tourism_status": null,
    "local_emirate_requirements": null,
    "payable_total": null
  }
}

```

## [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md)

```text
# review: Establishment Card Issuance - ICP

Source: AE-ICP-ESTABLISHMENT
URL: https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e6d
Captured: 2026-11-07T10:48:44 UTC
Warning: No publication or effective date in source. Independent human review of text extraction is pending.

---

## 1. Amounts Not Suitable for a Single General Invoice

### 1.1 Tourism Financial Guarantee - 75,000 AED
Reason: This is a refundable financial guarantee (kafalah/deposit), NOT a service fee.
It is lodged as security and is recoverable upon termination. Bundling it into a service
fee invoice mixes recoverable and non-recoverable amounts and misleads the applicant.
Ref: [AE-ICP-ESTABLISHMENT#p1:L133-L133]

### 1.2 System Subscription Guarantee - 1,000 AED
Reason: A refundable deposit held as security for system access; returned on termination.
Must not appear on the same line as service fees.
Ref: [AE-ICP-ESTABLISHMENT#p1:L134-L134]

### 1.3 Guarantee Deposit Administrative Fee - 20 AED
Reason: An administrative charge linked only to the act of lodging the financial guarantee,
not to the issuance service itself. Needs a separate line item tied to the guarantee process
so its nature is transparent to the applicant.
Ref: [AE-ICP-ESTABLISHMENT#p1:L135-L135]

### 1.4 Electronic System Subscription - 2,000 AED
Reason: This is a recurring annual subscription fee, not a one-time issuance fee.
It must be shown separately from the per-year issuance fee (100 AED) to make its
recurring nature visible. Conflating the two hides the true ongoing cost.
Government ref: [AE-ICP-ESTABLISHMENT#p1:L129-L129]
Private ref:    [AE-ICP-ESTABLISHMENT#p1:L136-L136]

Practical summary: A standard issuance invoice should contain only:
  application fee (100) + issuance fee per year x N years + smart services fee (100).
Guarantees and the subscription must appear as separate clearly-labelled items
with a recoverable / non-recoverable tag on each.

---

## 2. Free-Zone Company Path and Conditions

### 2.1 Filing Channel
Free-zone companies do NOT file directly via the ICP smart portal or mobile app.
They must file THROUGH the Free Zone Authority they belong to.
Ref: [AE-ICP-ESTABLISHMENT#p1:L117-L117]

### 2.2 Applicable Fees (same as Private Sector tab)
- Application fee:          100 AED  [AE-ICP-ESTABLISHMENT#p1:L130-L130]
- Annual issuance fee:      100 AED  [AE-ICP-ESTABLISHMENT#p1:L131-L131]
- Smart services fee:       100 AED  [AE-ICP-ESTABLISHMENT#p1:L132-L132]
- System subscription:    2,000 AED  [AE-ICP-ESTABLISHMENT#p1:L136-L136]
- System guarantee:        1,000 AED  [AE-ICP-ESTABLISHMENT#p1:L134-L134]
- Guarantee deposit fee:      20 AED  [AE-ICP-ESTABLISHMENT#p1:L135-L135]
- Tourism guarantee (if applicable): 75,000 AED  [AE-ICP-ESTABLISHMENT#p1:L133-L133]

### 2.3 Required Documents (same as Private Sector)
Ref: [AE-ICP-ESTABLISHMENT#p1:L142-L146]
- Trade license (LLC: include names of relevant owners)
- Signature authorization letter
- Articles of association (for partnerships)
- Any local government requirements per emirate

---

## 3. Authorized Signatories - Conditions

### 3.1 Core Condition (all categories)
A valid ID card OR unified number (for visitors without an ID yet) of at least one
authorized signatory is mandatory. No procedure can begin without it.
Ref: [AE-ICP-ESTABLISHMENT#p1:L114-L114]

### 3.2 Government Entities
- An official letter requesting file opening, signed by the board chairperson
  or their delegate. [AE-ICP-ESTABLISHMENT#p1:L140-L140]
- A signature authorization letter listing the authorized signatories.
  [AE-ICP-ESTABLISHMENT#p1:L141-L141]
- Establishment decree confirming the body exists by law.
  [AE-ICP-ESTABLISHMENT#p1:L123-L123]

### 3.3 Private Sector and Free-Zone Companies
- Signature authorization letter. [AE-ICP-ESTABLISHMENT#p1:L144-L144]
- Articles of association for partnerships. [AE-ICP-ESTABLISHMENT#p1:L145-L145]
- The source does not further specify a required signatory rank for private entities;
  only the authorization letter is mandated.

---

## 4. Unknown Inputs (unknown_inputs)

| Field                      | Reason |
|----------------------------|--------|
| applicant_category         | Not provided; determines entire fee structure and document set |
| years                      | Number of issuance years unknown; issuance fee = 100 x years |
| tourism_status             | Whether establishment is a tourism entity; triggers 75,000 AED guarantee |
| local_emirate_requirements | Vary per emirate; not specified in the federal document [AE-ICP-ESTABLISHMENT#p1:L146-L146] |
| payable_total              | Cannot be computed without category, years, and tourism status |

---

## 5. Penalties

| Violation                                          | Amount (AED) | Ref |
|----------------------------------------------------|-------------|-----|
| Non-compliance with ICP instructions or breaching establishment commitments | 2,000 | [AE-ICP-ESTABLISHMENT#p1:L118-L118] |
| Obtaining entry visas for an inactive establishment | 20,000 | [AE-ICP-ESTABLISHMENT#p1:L119-L119] |
| Misuse of smart services                           | 2,000 | [AE-ICP-ESTABLISHMENT#p1:L120-L120] |

---

## 6. Evidence Limits

- No effective or publication date for the fee schedule is given in the source.
- The source does not explicitly clarify whether free-zone companies face separate
  guarantee rules from mainland private companies within the shared tab.
- No table in the source distinguishes free-zone fees from private-sector fees.
- Human review of document text extraction is pending per source metadata.

```
