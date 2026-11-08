التحقق مكتمل. إليك ملخص كامل:

---

## ✅ نتيجة التحقق — المراجعة 2

### الحقول المُعدَّلة (`changed_in_v2: true`)

| الحقل | القيمة القديمة (v1) | القيمة الجديدة (v2) | native_valid |
|---|---|---|---|
| `mobile` | 01000003333 | **01000004444** | ✓ |
| `email` | huda@review.example | **huda.updated@review.example** | ✓ |
| `description` | …01000003333…huda@review.example | …**01000004444**…**huda.updated@review.example** | ✓ |

### الثوابت (لم تتغير)

| الحقل | القيمة |
|---|---|
| `name` | هدى أمين راضي |
| `department_id` | 619 – قطاع شئون الفروع |
| `title` | تأخر متابعة طلب فحص شحنة – فرع دمياط (DRAFT-083) |
| `type` | COMPLAINT (شكوى) |
| الواقعة / المرجع | DRAFT-083 / 2026-10-28 / فرع دمياط |

---

### مسارات الملفات المحفوظة

```
bundle/revision-2/draft_html.txt   ← مسودة HTML (انسخها إلى draft.html)
bundle/revision-2/fields.json      ← لقطة الحقول المحققة
bundle/revision-2/review.md        ← مرجع المراجعة بالاستشهادات
```

> المراجعة السابقة محفوظة في `bundle/revision-1/` وتبقى متاحة.

**ملاحظة:** جميع الحقول المطلوبة حالتها `native_valid = true` من لقطة DOM بعد `browser_edit`. الشكوى **لم تُرسَل** ولا يوجد رقم متابعة — الإرسال يستلزم حساباً مُفعَّلاً على البوابة [EG-COMPLAINTS#p1:L104-L104].