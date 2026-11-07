الحزمة محفوظة بنجاح (المراجعة 2). إليك ملخص ما تغيّر وما بقي، مع المسارات:

---

## ✅ تأكيد الحفظ — المراجعة 2

| الملف | المسار المحلي |
|---|---|
| نتيجة JSON | `bundle/revision-2/result.json` |
| ملف المراجعة | `bundle/revision-2/review.md` |
| الملف المرتبط (أصل) | `bundle/revision-2/linked_form.pdf` |

---

## ما تغيّر في هذه المراجعة

### `result.json`

| الحقل | قبل (domestic) | بعد (abroad) |
|---|---|---|
| `scope` | `"domestic"` | **`"abroad"`** |
| `inspection_timing` | `"during_renewal"` | **`"after_return"`** |
| `requirements` | 4 بنود: تأمين + فحص + بطاقة مدنية + دفتر الملكية | **5 بنود** معدّلة: التجديد في موعده + إثبات الوجود خارجاً + تنبيه كتابي + فحص بعد العودة + تأمين بعد العودة |
| باقي الحقول | بقيت كما هي | بقيت كما هي |

المتغيّرات مستندة إلى [KW-VEHICLE-ABROAD#p1:L79-L80].

---

## ما بقي كما هو

- **`renewal_fee_kwd: 5`** — من [KW-VEHICLE-RENEW#p1:L80-L80]؛ لم يُنصّ عليه مستقلاً في صفحة الخارج لكن لا ما ينفيه.
- **`conditional_late_fee_kwd: 5`** — نفس المصدر، تطبيقه على الخارج غير مؤكد.
- **`renew_at_due_date: true`** — صريح في [KW-VEHICLE-ABROAD#p1:L79-L79].
- **`linked_form`** — الملف المرتبط نفسه وتدقيقه (`renewal_form_confirmed: false`, `ready_to_submit: false`) محفوظان؛ العنوان المطبوع «**معاملة بدل فاقد إجازة تسيير مركبة**» [KW-LINKED-VEHICLE-FORM#p1:L3-L3] يؤكد أنه لمعاملة الرخصة المفقودة لا التجديد.
- **`unknown_inputs`** — جميع القيم `null`؛ `return_date` أصبح أهم في هذا النطاق لتحديد موعد الفحص والتأمين بعد العودة.
