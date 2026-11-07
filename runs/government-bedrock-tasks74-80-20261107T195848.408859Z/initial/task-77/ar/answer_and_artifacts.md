# Actual API answer and saved files

Task 77 · tools `ar` · initial · termination `final`.

This is the retained model output, not the authored reference. Human review is pending.

[Exact API walkthrough](api_walkthrough.md) · [Frozen record](record.json) · [Automatic findings](evaluation.pending.json) · [Blank review](review.template.json)

## Complete final response

تم حفظ الحزمة بنجاح. إليك الملخص الكامل مع المسارات والشرح:

---

## ✅ تم الحفظ — المسارات المحلية

| الملف | المسار |
|-------|--------|
| `security_standard.pdf` | `bundle/revision-1/security_standard.pdf` |
| `review.md` | `bundle/revision-1/review.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## 📄 المعيار: Security Features Implementation Standards v1.2

**المصدر:** صفحة المتطلبات الأمنية على موقع هيئة الزكاة — [SA-SECURITY-PAGE]، الملف المباشر محفوظ بـ SHA-256: `9049935ee...e704d4`  
**الإصدار والتاريخ:** v1.2 بتاريخ 2023-05-19 [SA-SECURITY-STANDARD#p1:L10-L10]

---

## 🔢 القيم المستخرجة من النص (result.json)

| الحقل | القيمة | المصدر في الوثيقة |
|-------|--------|------------------|
| `standard_version` | `"1.2"` | [SA-SECURITY-STANDARD#p1:L10] |
| `standard_date` | `"2023-05-19"` | [SA-SECURITY-STANDARD#p1:L10] |
| `qr_max_characters` | `700` | [SA-SECURITY-STANDARD#p25:L6] |
| `tag_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L12] |
| `length_bytes` | `1` | [SA-SECURITY-STANDARD#p25:L14] |
| `hash_bytes` | `32` | [SA-SECURITY-STANDARD#p25:L17] |
| `previous_invoice_hash_algorithm` | `"SHA-256"` | [SA-SECURITY-STANDARD#p25:L2-L3] |
| `tag5_business_term` | `"BT-110"` | [SA-SECURITY-STANDARD#p26:L7] |
| `simplified_ca_signature_tag` | `9` | [SA-SECURITY-STANDARD#p26:L12-L13] |

---

## 🗂️ ترتيب اعتماد خطوات الاختبار (من الأبسط إلى الأعمق)

### الخطوة 1 — بنية TLV للـ QR (لا تحتاج مفاتيح)
فكّ ترميز Base64 لقيمة حقل QR في XML، ثم تحقق:
- الوسوم 1–5: كل وسم **بايت واحد** + طول **بايت واحد** + قيمة UTF-8
- الوسم 6: بايت وسم + بايت طول `= 32` + قيمة ثنائية 32 بايتاً  
[SA-SECURITY-STANDARD#p25:L9-L18]

### الخطوة 2 — قراءة الحقول الواضحة (Tags 1–5)
قراءة اسم البائع (Tag 1)، الرقم الضريبي (Tag 2)، الطابع الزمني ISO 8601 (Tag 3)، إجمالي الفاتورة (Tag 4)، إجمالي ضريبة القيمة المضافة = **BT-110 بالضبط** (Tag 5) [SA-SECURITY-STANDARD#p26:L2-L7] — ومقارنتها بمحتوى XML.

### الخطوة 3 — تجزئة XML (Tag 6)
إعادة حساب SHA-256 لمحتوى XML بعد تطبيق التحويلات الثلاث (استبعاد `UBLExtensions`، `Signature`، `AdditionalDocumentReference[cbc:ID='QR']`)، ومقارنته بقيمة Tag 6. [SA-SECURITY-STANDARD#p20:L17-L31]

### الخطوة 4 — تسلسل الفواتير
التحقق أن تجزئة XML للفاتورة السابقة بنفس التحويلات = الحقل المضمّن في الفاتورة الحالية. الخوارزمية هي **SHA-256** فقط. [SA-SECURITY-STANDARD#p25:L1-L3]

### الخطوة 5 — الشهادة الرقمية (يحتاج فاتورة + شهادة)
قراءة `ds:X509Certificate` من XAdES، التحقق من المُصدر (ZATCA CA)، وخوارزمية التوقيع (SHA256withECDSA)، وطول المفتاح P-256. [SA-SECURITY-STANDARD#p13:L1-L6] + [SA-SECURITY-STANDARD#p14:L4-L15]

### الخطوة 6 — التحقق من التوقيع (Tag 7)
التحقق من توقيع ECDSA على التجزئة بالمفتاح العام المستخرج من الشهادة. يحتاج الفاتورة + الشهادة فقط (لا مفتاح خاص). [SA-SECURITY-STANDARD#p26:L9]

### الخطوة 7 — توقيع CA على الختم (Tag 9 — خاص بالمبسطة)
التحقق من توقيع ZATCA CA المضمّن في Tag 9 باستخدام المفتاح العام لـ CA من هيئة الزكاة. [SA-SECURITY-STANDARD#p26:L12-L13]

---

## ❌ ما يبقى غير مختبَر (بدون المدخلات)

| المحور | السبب |
|--------|-------|
| صحة توقيع XAdES الكامل (Tag 7) | يحتاج الفاتورة الفعلية XML للمعالجة |
| توقيع ZATCA CA (Tag 9) | يحتاج المفتاح العام لـ CA من هيئة الزكاة |
| تسلسل الفواتير عبر سلسلة طويلة | يحتاج N فاتورة متتابعة |
| التحقق من انتهاء صلاحية الشهادة / إلغاؤها (CRL/OCSP) | يحتاج اتصالاً حياً + الشهادة |
| صحة التوقيع بالمفتاح الخاص نفسه | **سري بطبيعته** — لا يُستنتج ولا يُكشف |

---

## 🔤 الفرق بين طول UTF-8 والحروف

حقل **Length** في TLV يُخزّن **عدد بايتات UTF-8** لا عدد الحروف [SA-SECURITY-STANDARD#p25:L14]:
- حرف ASCII (أرقام، نقطة، مسافة، تقريباً كل حقول الأسعار) = **1 بايت = 1 حرف**
- حرف عربي = **2 بايت في UTF-8** ← يُكتب في Length القيمة **2** لكل حرف
- رمز SMP (نادر) = 4 بايتات

**مثال:** اسم بائع عربي من 8 حروف → Length = **16** (لا 8). حقل Tag 5 (رقم بأرقام لاتينية) = عدد الأرقام مباشرة.

الحد الأقصى 700 حرف ينطبق على **سلسلة Base64 الناتجة** (كل حرف فيها بايت واحد)، وليس على TLV الخام. [SA-SECURITY-STANDARD#p25:L6]

---

## 🔐 دور الشهادة والمعلومات السرية

| العنصر | الدور | في QR/XML | سري؟ |
|--------|-------|-----------|-------|
| **الشهادة الرقمية** | تحمل المفتاح العام + هوية البائع، تُضمَّن في `ds:X509Certificate` في XAdES، وفي Tag 8 في QR | نعم (مُعلن) | لا |
| **المفتاح الخاص** | ينشئ التوقيع ECDSA فقط — لا يظهر في أي مكان | لا | **نعم دائماً** |
| **السر OAuth (Secret)** | يُستخدم فقط في مصادقة API مع هيئة الزكاة — لا علاقة له ببنية QR أو XAdES | لا | **نعم** |
| **مفتاح CA العام** | يُستخدم للتحقق من Tag 9 (توقيع CA على المبسطة) — يصدر من هيئة الزكاة | مُدمج في التوقيع | لا |

[SA-SECURITY-STANDARD#p27:L5-L7] + [SA-SECURITY-STANDARD#p26:L12-L13] + [SA-SECURITY-STANDARD#p21:L7-L10]

## Actual files, including earlier revisions

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1,062 bytes

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 11,407 bytes

- [bundle/revision-1/security_standard.pdf](artifacts/bundle/revision-1/security_standard.pdf) — 737,722 bytes

- [downloads/SA-SECURITY-STANDARD.pdf](artifacts/downloads/SA-SECURITY-STANDARD.pdf) — 737,722 bytes



Files preserve every committed revision; use the latest complete bundle for the final deliverable and earlier required stages for correction review. A downloaded blank form is not a completed application.
