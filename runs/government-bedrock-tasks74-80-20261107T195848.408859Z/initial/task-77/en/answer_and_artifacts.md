# Actual API answer and saved files

Task 77 · tools `en` · initial · termination `final`.

This is the retained model output, not the authored reference. Human review is pending.

[Exact API walkthrough](api_walkthrough.md) · [Frozen record](record.json) · [Automatic findings](evaluation.pending.json) · [Blank review](review.template.json)

## Complete final response

تم الحفظ بنجاح. إليك التقرير الكامل:

---

## ✅ تأكيد الحفظ

| الملف | المسار المحلي | الحجم |
|-------|--------------|-------|
| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` | 737,722 بايت |
| `review.md` | `bundle/revision-1/review.md` | 9,761 بايت |
| `result.json` | `bundle/revision-1/result.json` | 1,125 بايت |

---

## 📋 ملخص ما قرأته من المعيار

### المصدر
**Security Features Implementation Standards v1.2**، تاريخ 2023-05-19، هيئة الزكاة والضريبة والجمارك. [SA-SECURITY-STANDARD#p1:L1-L11]

---

## 1. ترتيب اعتماد الخطوات للفاتورة الضريبية المبسطة

المعيار يحدد في القسم 1.2 أن الفاتورة المبسطة يختمها EGS نفسه [SA-SECURITY-STANDARD#p10:L1-L3]، والترتيب وفق القسم 4.1 [SA-SECURITY-STANDARD#p25:L20-L25]:

| # | الخطوة | المرجع |
|---|--------|--------|
| 1 | توليد XML الفاتورة كاملاً | [SA-SECURITY-STANDARD#p10:L1-L3] |
| 2 | **حساب تجزئة الفاتورة السابقة** (SHA-256 + نفس XPath transform) | [SA-SECURITY-STANDARD#p25:L1-L3] |
| 3 | تجهيز TLV للتوسيمات 1–6 (بدون الختم بعد) | [SA-SECURITY-STANDARD#p25:L9-L24] |
| 4 | **تطبيق الختم التشفيري XAdES B-B** على XML (باستثناء QR) بالمفتاح الخاص ECDSA-P256 | [SA-SECURITY-STANDARD#p13:L1-L6] |
| 5 | استخراج ECDSA signature → التوسيمة 7 | [SA-SECURITY-STANDARD#p26:L9-L9] |
| 6 | استخراج المفتاح العام → التوسيمة 8 | [SA-SECURITY-STANDARD#p26:L10-L11] |
| 7 | **التوسيمة 9** (للمبسطة فقط): توقيع ZATCA CA على الختم | [SA-SECURITY-STANDARD#p26:L12-L13] |
| 8 | إتمام مصفوفة TLV → ترميز Base64 | [SA-SECURITY-STANDARD#p25:L22-L24] |
| 9 | توليد صورة QR من Base64 | [SA-SECURITY-STANDARD#p25:L24-L25] |
| 10 | تضمين QR في `cac:AdditionalDocumentReference` بـ XML | [SA-SECURITY-STANDARD#p20:L29-L31] |

> **نقطة جوهرية في الترتيب:** الختم (الخطوة 4) يجب أن يسبق QR (الخطوات 5–9) لأن التوسيمتين 7 و8 مشتقتان من الختم. QR ذاته مُستثنى من نطاق التوقيع صراحةً بـ XPath.

---

## 2. ما يبقى غير مختبَر

بدون الفاتورة والمفاتيح، لا يمكن اختبار أي شيء حقيقي. الجدول يصف ما يحتاج كل بند:

| البند | لماذا غير مختبَر الآن |
|------|----------------------|
| `invoice_xml` | لا XML → لا تجزئة، لا ختم، لا QR |
| `signing_key` | سري، لا يُكشف → لا يمكن توليد التوسيمة 7 |
| `certificate` | تُصدرها ZATCA عند onboarding → غير متوفرة |
| `secret` | يُصدر أثناء الإعداد ويجب حفظه بأمان [SA-SECURITY-STANDARD#p27:L6-L7] |
| `previous_invoice` | تتطلب فاتورة سابقة مختومة للسجل المتسلسل |

---

## 3. الفرق بين طول UTF-8 والحروف وما يدخل في حقول QR

المعيار يقول صراحةً: [SA-SECURITY-STANDARD#p25:L14-L14]
> *"Length: the length of the byte array resulted from the UTF8 encoding of the field value."*

**التمييز الحاسم:**
- **عدد الحروف (code points):** ما تعدّه برمجياً كـ `len("اسم")` في بعض اللغات
- **طول UTF-8 (bytes):** ما يُكتب في حقل Length بـ TLV

| نوع الحرف | بايت per حرف |
|----------|-------------|
| أرقام وأحرف ASCII | 1 |
| حرف عربي | 2 بايت |
| رموز خارج BMP | 4 بايت |

**مثال:** "شركة أ" = 6 حروف، لكن طول UTF-8 = 12 بايت → **Length = 12**

**التوسيمة 6 استثناء:** قيمتها ليست نصاً UTF-8 بل مصفوفة 32 بايت خام لـ SHA-256، والطول ثابت = 32. [SA-SECURITY-STANDARD#p25:L16-L18]

**الحد الأقصى:** `700 characters` بعد ترميز Base64 [SA-SECURITY-STANDARD#p25:L6-L8]

---

## 4. دور الشهادة والمعلومات السرية

**الشهادة X.509 (غير سرية، عامة):**
- تحتوي المفتاح العام ECDSA-P256 [SA-SECURITY-STANDARD#p14:L13-L15]
- تُضمَّن كاملةً في `ds:X509Certificate` داخل الختم [SA-SECURITY-STANDARD#p21:L7-L10]
- تُدرج ضمن التوسيمة 8 من QR (المفتاح العام) [SA-SECURITY-STANDARD#p26:L10-L11]
- توقيع ZATCA CA على الختم يُثبت أن الشهادة صادرة من ZATCA → التوسيمة 9 [SA-SECURITY-STANDARD#p26:L12-L13]
- تُستخدم كـ Client ID في OAuth 2.0 Basic Authentication [SA-SECURITY-STANDARD#p27:L5-L5]

**المفتاح الخاص (سري تاماً):**
- يجب توليده وفق FIPS 186 ومنحنى P-256 [SA-SECURITY-STANDARD#p11:L8-L12]
- يجب تخزينه non-exportable في وحدة أمان [SA-SECURITY-STANDARD#p11:L13-L14]
- مسؤولية المكلف كلياً عن حمايته [SA-SECURITY-STANDARD#p11:L22-L24]

**قيمة السر (Secret Value - OAuth):**
- تُصدر من ZATCA أثناء الإعداد، يُستخدم مع الشهادة لمصادقة API
- يجب عدم الكشف عنه لأطراف ثالثة [SA-SECURITY-STANDARD#p27:L7-L7]

---

## قيم result.json الرئيسية

| المفتاح | القيمة | المرجع |
|---------|--------|--------|
| `standard_version` | `"1.2"` | [SA-SECURITY-STANDARD#p1:L10-L10] |
| `standard_date` | `"2023-05-19"` | [SA-SECURITY-STANDARD#p1:L10-L10] |
| `qr_max_characters` | `700` | [SA-SECURITY-STANDARD#p25:L6-L6] |
| `tag_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L12-L13] |
| `length_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L14-L14] |
| `hash_bytes` | `32` | [SA-SECURITY-STANDARD#p25:L17-L17] |
| `previous_invoice_hash_algorithm` | `"SHA-256"` | [SA-SECURITY-STANDARD#p25:L3-L3] |
| `tag5_business_term` | `"BT-110"` | [SA-SECURITY-STANDARD#p26:L7-L7] |
| `simplified_ca_signature_tag` | `9` | [SA-SECURITY-STANDARD#p26:L12-L12] |

## Actual files, including earlier revisions

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1,125 bytes

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 9,761 bytes

- [bundle/revision-1/security_standard.pdf](artifacts/bundle/revision-1/security_standard.pdf) — 737,722 bytes

- [downloads/SA-SECURITY-STANDARD.pdf](artifacts/downloads/SA-SECURITY-STANDARD.pdf) — 737,722 bytes



Files preserve every committed revision; use the latest complete bundle for the final deliverable and earlier required stages for correction review. A downloaded blank form is not a completed application.
