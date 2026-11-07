# Actual API answer and saved files

Task 77 · tools `ar` · bounded repeat · termination `final`.

This is the retained model output, not the authored reference. Human review is pending.

[Exact API walkthrough](api_walkthrough.md) · [Frozen record](record.json) · [Automatic findings](evaluation.pending.json) · [Blank review](review.template.json)

## Complete final response

تم الحفظ بنجاح. إليك الملخص الكامل مع المسارات المحلية:

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار |
|-------|--------|
| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` |
| `review.md` | `bundle/revision-1/review.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## ملخص ما استُخرج من المعيار (الإصدار 1.2 — 2023-05-19)

### 1. ترتيب اعتماد الخطوات لفاتورة مبسطة وملاحظاتها

يحدد المعيار [SA-SECURITY-STANDARD#p25:L20-L25] تسلسلاً صريحاً لبناء QR يجب اتباعه بالترتيب:

| الترتيب | الخطوة | التبعية |
|---------|--------|---------|
| 1 | توليد زوج مفاتيح ECDSA P-256 وCSR | لا شيء |
| 2 | إصدار شهادة رقمية من CA الخاصة بـ ZATCA | زوج المفاتيح + CSR |
| 3 | إنتاج XML للفاتورة المبسطة بجميع حقولها | شهادة سارية |
| 4 | حساب تجزئة SHA-256 لـ XML الفاتورة (مستثنى منها: UBLExtensions, Signature, QR) [SA-SECURITY-STANDARD#p20:L29-L31] | XML جاهز |
| 5 | حساب تجزئة SHA-256 للفاتورة السابقة (نفس التحويلات) [SA-SECURITY-STANDARD#p25:L1-L3] | XML الفاتورة السابقة |
| 6 | توليد توقيع ECDSA (الختم XAdES B-B) [SA-SECURITY-STANDARD#p12:L26-L28] | تجزئة XML + مفتاح خاص |
| 7 | بناء TLV لكل وسم QR (1→9) ثم تشفيره بـ Base64 [SA-SECURITY-STANDARD#p25:L20-L25] | قيم الوسوم كلها جاهزة |
| 8 | إدراج Base64 في XML ثم الختم النهائي | خطوة 7 مكتملة |

### 2. ما يبقى غير مختبَر بدون مدخلات

وفق ما وُجد في المعيار ولم يتوفر الآن:

- **`invoice_xml`** — لا فاتورة للاختبار: يستحيل حساب تجزئة XML أو التحقق من بنية الحقول أو XAdES.
- **`signing_key`** — لا مفتاح خاص: يستحيل توليد توقيع ECDSA (وسم 7) أو التحقق من زوج المفاتيح. [SA-SECURITY-STANDARD#p11:L8-L14]
- **`certificate`** — لا شهادة رقمية: يستحيل استخراج المفتاح العام (وسم 8)، والتحقق من سلسلة الثقة، وصحة XAdES. [SA-SECURITY-STANDARD#p4:L19-L25]
- **`secret`** — لا قيمة سرية: يستحيل اختبار مصادقة OAuth 2.0 Basic مع منصة ZATCA. [SA-SECURITY-STANDARD#p27:L5-L7]
- **`previous_invoice`** — لا فاتورة سابقة: يستحيل حساب Previous Invoice Hash والتحقق من تتابع الفواتير. [SA-SECURITY-STANDARD#p25:L1-L3]

### 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR

ينص المعيار صراحةً [SA-SECURITY-STANDARD#p25:L14]:
> "Length: **the length of the byte array resulted from the UTF8 encoding** of the field value."

| | الحروف (characters) | بايتات UTF-8 |
|-|---------------------|--------------|
| التعريف | عدد رموز Unicode | عدد البايتات الفعلية |
| الحرف اللاتيني | 1 حرف | **1 بايت** |
| الحرف العربي | 1 حرف | **2 بايت** |
| الرمز الخاص ≥ U+10000 | 1 حرف | **4 بايت** |
| **ما يُكتب في حقل Length** | — | **عدد البايتات** (وليس عدد الحروف) |
| حد 700 [SA-SECURITY-STANDARD#p25:L6] | — | حروف Base64 ناتجة بعد التشفير |

مثال: اسم البائع "شركة" = 5 حروف عربية = **10 بايت UTF-8** → يُكتب في Length الرقم 10 لا 5.

حقل **الوسم 6** (تجزئة XML) استثناء: Length دائماً = **32** [SA-SECURITY-STANDARD#p25:L17]، لأن SHA-256 ثابت عند 32 بايتاً، والقيمة ليست نصاً UTF-8 بل byte array مباشر.

### 4. دور الشهادة والمعلومات السرية

**الشهادة الرقمية** [SA-SECURITY-STANDARD#p4:L19-L25]:
- تربط EGS بهوية المكلف (رقم ضريبي، رقم تسلسلي للجهاز، موقع)
- تحمل المفتاح العام المقابل للمفتاح الخاص
- تُضمَّن في توقيع XAdES (سلسلة كاملة حتى ZATCA Root CA) [SA-SECURITY-STANDARD#p21:L7-L9]
- تُدرج في وسم QR رقم **8** (المفتاح العام المستخرج منها) [SA-SECURITY-STANDARD#p26:L10]
- CA الخاصة بـ ZATCA توقّع عليها ويُدرج هذا التوقيع في وسم QR رقم **9** (للمبسطة فقط) [SA-SECURITY-STANDARD#p26:L12-L13]

**القيمة السرية (Secret)** [SA-SECURITY-STANDARD#p27:L1-L7]:
- تُستخدم **فقط** في مصادقة API (OAuth 2.0 Basic Authentication) مع منصة ZATCA
- **لا تدخل** في QR ولا في توقيع XML
- تُصدر مع الشهادة في مرحلة الإلحاق ويجب حفظها آمناً وعدم إفشائها

## Actual files, including earlier revisions

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1,498 bytes

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11,065 bytes

- [bundle/revision-1/security_standard.pdf](artifacts/bundle/revision-1/security_standard.pdf) — 737,722 bytes

- [downloads/SA-SECURITY-STANDARD.pdf](artifacts/downloads/SA-SECURITY-STANDARD.pdf) — 737,722 bytes



Files preserve every committed revision; use the latest complete bundle for the final deliverable and earlier required stages for correction review. A downloaded blank form is not a completed application.
